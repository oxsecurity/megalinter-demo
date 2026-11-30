# MegaLinter demo

A small weather service used to show [MegaLinter](https://megalinter.io) in action.

The pull requests of this repository contain **deliberate errors**: they are the examples of the
animation on the [MegaLinter home page](https://megalinter.io/latest/).

## Run MegaLinter

- In CI: see [the MegaLinter workflow](.github/workflows/mega-linter.yml)
- On your machine, without Docker: `npx mega-linter-runner@beta --native`

## Weather alerts

#### Configuration

Alerts are sent when we recieve a storm warning for a city of `config/alerts.yml`.
