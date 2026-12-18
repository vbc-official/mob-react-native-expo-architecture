<#
.SYNOPSIS
PowerShell runner for standalone skill repository mob-react-native-expo-architecture.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/mob-react-native-expo-architecture'
)

$ErrorActionPreference = 'Stop'
$SkillId = '076'
$SkillSlug = 'mob-react-native-expo-architecture'
$RepoUrl = 'https://github.com/vbc-official/mob-react-native-expo-architecture.git'

$RequiredInputs = @(
    @{ Field = 'Expo SDK & RN Version'; Detail = 'Target Expo SDK version, React Native release, and New Architecture status.' },
    @{ Field = 'Navigation Topology'; Detail = 'Auth gates, tab bars, nested stacks, modals, and deep-link route map.' },
    @{ Field = 'Native Capabilities'; Detail = 'Required hardware or OS APIs such as camera, biometrics, or background tasks.' },
    @{ Field = 'Target Platforms'; Detail = 'iOS, Android, and optional web parity requirements with minimum OS versions.' }
)
$Checklist = @(
    'Modular src/features/* and app/* directory layout with typed routes enabled.',
    'Validated app.config.ts with explicit permissions, bundle IDs, and Hermes settings.',
    'Passing TypeScript strict check and npx expo-doctor report.',
    'Verified EAS development build running on both iOS and Android targets.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'React Native and Expo Router Modular App Architecture'
            Category = 'Mobile, Desktop & Extensions'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
