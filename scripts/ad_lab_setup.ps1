# Lab 01 - Active Directory setup (run on YOUR lab Domain Controller only, as Admin)
# Creates OUs, groups and test users for zainlab.local
Import-Module ActiveDirectory
foreach ($ou in "IT","HR","Sales") {
  if (-not (Get-ADOrganizationalUnit -Filter "Name -eq '$ou'" -ErrorAction SilentlyContinue)) {
    New-ADOrganizationalUnit -Name $ou -Path "DC=zainlab,DC=local" } }
foreach ($g in "IT-Admins","HR-Users","Sales-Users") {
  if (-not (Get-ADGroup -Filter "Name -eq '$g'" -ErrorAction SilentlyContinue)) {
    New-ADGroup -Name $g -GroupScope Global -Path "OU=IT,DC=zainlab,DC=local" } }
Write-Host "OUs and groups ready. Create users with New-ADUser, reset with Set-ADAccountPassword, unlock with Unlock-ADAccount."
