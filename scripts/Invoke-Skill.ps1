<#
.SYNOPSIS
PowerShell runner for standalone skill repository str-cofounder-equity-vesting-split.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/str-cofounder-equity-vesting-split'
)

$ErrorActionPreference = 'Stop'
$SkillId = '383'
$SkillSlug = 'str-cofounder-equity-vesting-split'
$RepoUrl = 'https://github.com/vbc-official/str-cofounder-equity-vesting-split.git'

$RequiredInputs = @(
    @{ Field = 'Co-Founder Profiles'; Detail = 'Each founder''s full-time vs part-time status, role (CEO/CTO/etc.), and start date.' },
    @{ Field = 'Pre-Incorporation Contributions'; Detail = 'Verified cash invested, working prototypes, patents, or customer contracts brought in.' },
    @{ Field = 'Compensation & Risk'; Detail = 'Salary foregone, personal guarantees, and full-time transition timeline.' },
    @{ Field = 'Jurisdiction & Entity Type'; Detail = 'Legal entity structure (e.g., Delaware C-Corp) and local tax election rules.' }
)
$Checklist = @(
    'Co-founder contribution scorecard and agreed equity split summary',
    'Vesting schedule, cliff, and double-trigger acceleration term summary',
    'IP assignment and founder stock restriction checklist for legal counsel',
    '30-day 83(b) election filing tracker with deadline alerts'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Fair Co-Founder Equity Splits, 4-Year Vesting, and 1-Year Cliffs'
            Category = 'Startup, SaaS & Business Finance'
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
