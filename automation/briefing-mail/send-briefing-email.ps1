param(
  [Parameter(Mandatory=$true)][string]$BodyPath,
  [string]$Subject = "Denní geopolitický briefing",
  [string]$SmtpServer = "smtp.gmail.com",
  [int]$Port = 587,
  [string]$From = $env:SMTP_USER,
  [string]$To = $env:SMTP_TO,
  [string]$User = $env:SMTP_USER,
  [string]$AppPassword = $env:SMTP_APP_PASSWORD
)

$ErrorActionPreference = 'Stop'

if (-not (Test-Path $BodyPath)) { throw "Body file not found: $BodyPath" }
if ([string]::IsNullOrWhiteSpace($From)) { throw "Missing SMTP_USER for From" }
if ([string]::IsNullOrWhiteSpace($To)) { throw "Missing SMTP_TO" }
if ([string]::IsNullOrWhiteSpace($User)) { throw "Missing SMTP_USER" }
if ([string]::IsNullOrWhiteSpace($AppPassword)) { throw "Missing SMTP_APP_PASSWORD" }

$body = Get-Content -Path $BodyPath -Raw -Encoding UTF8

$msg = New-Object System.Net.Mail.MailMessage
$msg.From = $From
$msg.To.Add($To)
$msg.Subject = $Subject
$msg.Body = $body
$msg.BodyEncoding = [System.Text.Encoding]::UTF8
$msg.SubjectEncoding = [System.Text.Encoding]::UTF8
$msg.IsBodyHtml = $false

$client = New-Object System.Net.Mail.SmtpClient($SmtpServer, $Port)
$client.EnableSsl = $true
$client.Credentials = New-Object System.Net.NetworkCredential($User, $AppPassword)
$client.Send($msg)

Write-Output "EMAIL_SENT"
