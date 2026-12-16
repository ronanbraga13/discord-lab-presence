$ErrorActionPreference = 'Stop'
$python = (Get-Command python.exe).Source
$pythonw = Join-Path (Split-Path $python) 'pythonw.exe'
$script = Join-Path $PSScriptRoot 'discord_lab.py'
if (!(Test-Path $pythonw) -or !(Test-Path $script)) {
    throw 'Python ou script do monitor nao encontrado.'
}
if (!(Test-Path (Join-Path $PSScriptRoot 'config.json'))) {
    throw 'Crie o arquivo config.json primeiro.'
}
$startup = [Environment]::GetFolderPath('Startup')
$wsh = New-Object -ComObject WScript.Shell
$shortcut = $wsh.CreateShortcut((Join-Path $startup 'DiscordLabPresence.lnk'))
$shortcut.TargetPath = $pythonw
$shortcut.Arguments = '"' + $script + '"'
$shortcut.WorkingDirectory = $PSScriptRoot
$shortcut.Save()
Write-Host 'Atalho de inicializacao criado.'
