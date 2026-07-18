[CmdletBinding()]
param(
    [ValidateSet('all', 'claude', 'codex', 'grok')]
    [string[]]$Agent = @('all'),
    [switch]$SkipDependencies,
    [switch]$SkipBrowser,
    [switch]$DryRun,
    [switch]$OpenCodex
)

$ErrorActionPreference = 'Stop'
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'
$RepoRoot = [IO.Path]::GetFullPath($PSScriptRoot)
$SkillRoot = Join-Path $RepoRoot 'skills\sansheng-distill'
$MarketplaceName = 'sansheng-distill-marketplace'
$PluginName = 'sansheng-distill'

function Invoke-External {
    param([string]$Command, [string[]]$Arguments, [switch]$AllowFailure)
    $rendered = "$Command " + ($Arguments -join ' ')
    if ($DryRun) {
        Write-Host "[dry-run] $rendered"
        $script:LastExternalExitCode = 0
        return
    }
    & $Command @Arguments
    $code = $LASTEXITCODE
    if ($code -ne 0 -and -not $AllowFailure) {
        throw "Command failed ($code): $rendered"
    }
    $script:LastExternalExitCode = $code
}

function Resolve-AgentSet {
    if ($Agent -contains 'all') { return @('claude', 'codex', 'grok') }
    return @($Agent | Select-Object -Unique)
}

function Require-Command([string]$Name) {
    $cmd = Get-Command $Name -ErrorAction SilentlyContinue
    if (-not $cmd) { throw "Required command not found: $Name" }
    return $cmd.Source
}

function Install-Dependencies {
    $python = Require-Command 'python'
    Invoke-External $python @('-m', 'pip', 'install', '-r', (Join-Path $RepoRoot 'requirements.txt'))
    if (-not $SkipBrowser) {
        Invoke-External $python @('-m', 'playwright', 'install', 'chromium')
    }
}

function Install-Claude {
    $claude = Require-Command 'claude'
    Invoke-External $claude @('plugin', 'marketplace', 'add', $RepoRoot, '--scope', 'user') -AllowFailure
    $add = $script:LastExternalExitCode
    if ($add -ne 0 -and -not $DryRun) {
        Invoke-External $claude @('plugin', 'marketplace', 'update', $MarketplaceName) -AllowFailure
    }
    Invoke-External $claude @('plugin', 'install', "$PluginName@$MarketplaceName", '--scope', 'user')
}

function Install-Codex {
    $pluginParent = [IO.Path]::GetFullPath((Join-Path $HOME 'plugins'))
    $target = [IO.Path]::GetFullPath((Join-Path $pluginParent $PluginName))
    if (-not $target.StartsWith($pluginParent, [StringComparison]::OrdinalIgnoreCase)) {
        throw "Unsafe Codex plugin target: $target"
    }
    if ($DryRun) {
        Write-Host "[dry-run] junction $target -> $RepoRoot"
    } else {
        New-Item -ItemType Directory -Path $pluginParent -Force | Out-Null
        if (Test-Path -LiteralPath $target) {
            $item = Get-Item -LiteralPath $target -Force
            $linkTarget = @($item.Target) -join ''
            if (-not $item.LinkType -or [IO.Path]::GetFullPath($linkTarget) -ne $RepoRoot) {
                throw "Codex plugin target already exists and is not this checkout: $target"
            }
        } else {
            New-Item -ItemType Junction -Path $target -Target $RepoRoot | Out-Null
        }
    }

    $python = Require-Command 'python'
    $marketplace = Join-Path $HOME '.agents\plugins\marketplace.json'
    $args = @((Join-Path $SkillRoot 'scripts\update_marketplace.py'), '--marketplace', $marketplace)
    if ($DryRun) { $args += '--dry-run' }
    Invoke-External $python $args

    $codex = Get-Command 'codex' -ErrorAction SilentlyContinue
    if ($codex) {
        Invoke-External $codex.Source @('plugin', 'add', "$PluginName@personal") -AllowFailure
        $code = $script:LastExternalExitCode
        if ($code -ne 0) {
            Write-Warning 'Codex CLI install failed; the plugin is staged in the personal marketplace. Install it from Codex Desktop after restart.'
        }
    } else {
        Write-Warning 'Codex CLI not found; the plugin is staged in the personal marketplace. Install it from Codex Desktop after restart.'
    }

    if ($OpenCodex -and -not $DryRun) {
        $encoded = [Uri]::EscapeDataString([IO.Path]::GetFullPath($marketplace))
        Start-Process "codex://plugins/$PluginName?marketplacePath=$encoded"
    }
}

function Install-Grok {
    $grok = Require-Command 'grok'
    Invoke-External $grok @('plugin', 'install', $RepoRoot, '--trust') -AllowFailure
    $code = $script:LastExternalExitCode
    if ($code -ne 0 -and -not $DryRun) {
        Invoke-External $grok @('plugin', 'update', $PluginName)
    }
}

if (-not (Test-Path -LiteralPath (Join-Path $SkillRoot 'SKILL.md'))) {
    throw "Invalid checkout: missing $SkillRoot\SKILL.md"
}

if (-not $SkipDependencies) { Install-Dependencies }
foreach ($name in Resolve-AgentSet) {
    switch ($name) {
        'claude' { Install-Claude }
        'codex' { Install-Codex }
        'grok' { Install-Grok }
    }
}

$python = Require-Command 'python'
Invoke-External $python @((Join-Path $SkillRoot 'scripts\doctor.py'))
Write-Host 'Installation complete. Restart the selected agent and open a new task.'
