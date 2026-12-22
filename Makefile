test:
	python3 -m pytest tests/ -v
demo:
	python3 scripts/subnet_calculator.py 192.168.10.0/24
	python3 scripts/log_analyzer.py 03-siem-soc/sample-logs/security.log
