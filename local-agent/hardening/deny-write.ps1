# Deny WRITE (but not read) on a folder for one local user, inherited down the tree.
# Run as an administrator. Changes only that user's entries; nobody else's access is touched.
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File deny-write.ps1 -User agent -Path D:\
#   powershell -NoProfile -ExecutionPolicy Bypass -File deny-write.ps1 -User agent -Path D:\agent\scripts -WhatIf
#
# Why .NET and not "icacls <path> /deny user:(W)": icacls adds SYNCHRONIZE to a write deny, and a denied
# SYNCHRONIZE breaks every file read for that user. This rule lists the write rights one by one instead.
# Undo: icacls <path> /remove:d <user>
[CmdletBinding(SupportsShouldProcess = $true)]
param(
    [Parameter(Mandatory = $true)][string]$User,
    [Parameter(Mandatory = $true)][string]$Path
)
$rights = [System.Security.AccessControl.FileSystemRights]'WriteData, AppendData, WriteExtendedAttributes, WriteAttributes, Delete, DeleteSubdirectoriesAndFiles, ChangePermissions, TakeOwnership'
$inherit = [System.Security.AccessControl.InheritanceFlags]'ContainerInherit, ObjectInherit'
$prop = [System.Security.AccessControl.PropagationFlags]::None
$account = New-Object System.Security.Principal.NTAccount("$env:COMPUTERNAME\$User")
$rule = New-Object System.Security.AccessControl.FileSystemAccessRule($account, $rights, $inherit, $prop, 'Deny')

# Read and write only the Access section (Get-Acl/Set-Acl would also try to rewrite owner and audit data).
$di = New-Object System.IO.DirectoryInfo($Path)
$acl = $di.GetAccessControl('Access')
$acl.AddAccessRule($rule)
if ($PSCmdlet.ShouldProcess($Path, "deny write for $User")) {
    $di.SetAccessControl($acl)
    $now = ($di.GetAccessControl('Access').Access | Where-Object { $_.IdentityReference -eq $account -and -not $_.IsInherited } |
            ForEach-Object { "$($_.AccessControlType):$($_.FileSystemRights)" }) -join ' ; '
    Write-Output "$Path :: $now"
}
