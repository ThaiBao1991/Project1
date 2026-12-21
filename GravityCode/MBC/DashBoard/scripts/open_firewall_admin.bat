@echo off
echo Opening Windows Firewall Inbound TCP ports 8000, 8001, 3000 for LAN access...
netsh advfirewall firewall delete rule name="MFA_Server_8000" >nul 2>&1
netsh advfirewall firewall delete rule name="MFA_WebAPI_8001" >nul 2>&1
netsh advfirewall firewall delete rule name="MFA_WebUI_3000" >nul 2>&1
netsh advfirewall firewall add rule name="MFA_Server_8000" dir=in action=allow protocol=TCP localport=8000
netsh advfirewall firewall add rule name="MFA_WebAPI_8001" dir=in action=allow protocol=TCP localport=8001
netsh advfirewall firewall add rule name="MFA_WebUI_3000" dir=in action=allow protocol=TCP localport=3000
echo Firewall rules added! LAN machines can now connect to ports 8000, 8001, 3000.
pause
