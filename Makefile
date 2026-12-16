.PHONY: build test demo grafico serve assets check clean

build:
	./bin/ara162 --version

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara162 demo

grafico:
	./bin/ara162 grafico assets/grafico.svg

serve:
	./bin/ara162 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara162 grafico /tmp/ara162-grafico-check.svg
	diff assets/grafico.svg /tmp/ara162-grafico-check.svg
	./bin/ara162 demo > /dev/null
	./bin/ara162 analisar exemplo/documento.json > /dev/null
	./bin/ara162 modelo email > /dev/null

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
