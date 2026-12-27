@echo off
echo === Test CLI ===
python cli.py add-course "Cours de test"
python cli.py list-courses

echo === Backup ===
python backup.py
for /f %%f in ('dir /b /o:n dump_universite_*.sql') do set DUMP=%%f

echo === Restauration dans universite_test ===
mysql -u root  -e "CREATE DATABASE IF NOT EXISTS universite_test"
mysql -u root  universite_test < %DUMP%

echo === Verification ===
mysql -u root  -e "SELECT * FROM universite_test.cours"