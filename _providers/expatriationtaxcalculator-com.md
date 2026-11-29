---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
api_count: 1
apis:
- description: API for Expatriation Tax Calculator providing calculator and enquiry tools.
  name: Expatriation Tax Calculator API
  slug: expatriation-tax-calculator-api
- baseURL: https://expatriationtaxcalculator.com
  baseurl_source: declared
  description: 'Expatriation Tax Calculator (https://expatriationtaxcalculator.com/): the site''s own MCP server, served from its domain. Exit tax calculator for 2026: the three covered expatriate tests, the $910,000 '
  name: Expatriation Tax Calculator API API
  slug: expatriation-tax-calculator-api-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/expatriationtaxcalculator-com/rules/expatriationtaxcalculator-com-rules.yml
  title: ''
  type: Spectral
  url: rules/expatriationtaxcalculator-com-rules.yml
- group: design
  href: https://artifacts.apis.io/expatriationtaxcalculator-com/vocabulary/expatriationtaxcalculator-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/expatriationtaxcalculator-com-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://expatriationtaxcalculator.com/terms
- group: design
  href: https://artifacts.apis.io/expatriationtaxcalculator-com/errors/expatriationtaxcalculator-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/expatriationtaxcalculator-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/expatriationtaxcalculator-com/conformance/expatriationtaxcalculator-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/expatriationtaxcalculator-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/expatriationtaxcalculator-com/llms/expatriationtaxcalculator-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/expatriationtaxcalculator-com-llms.txt
- group: build
  href: https://artifacts.apis.io/expatriationtaxcalculator-com/mcp/expatriationtaxcalculator-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/expatriationtaxcalculator-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/expatriationtaxcalculator-com/mcp/expatriationtaxcalculator-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/expatriationtaxcalculator-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/expatriationtaxcalculator-com/well-known/expatriationtaxcalculator-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/expatriationtaxcalculator-com-security.txt
- group: agent
  href: https://artifacts.apis.io/expatriationtaxcalculator-com/well-known/expatriationtaxcalculator-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/expatriationtaxcalculator-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/expatriationtaxcalculator-com/hosts/expatriationtaxcalculator-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/expatriationtaxcalculator-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/expatriationtaxcalculator-com/vendors/expatriationtaxcalculator-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/expatriationtaxcalculator-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://expatriationtaxcalculator.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://expatriationtaxcalculator.com/privacy/
- group: auth
  href: https://artifacts.apis.io/expatriationtaxcalculator-com/security/expatriationtaxcalculator-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/expatriationtaxcalculator-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/expatriationtaxcalculator-com/security/expatriationtaxcalculator-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/expatriationtaxcalculator-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://expatriationtaxcalculator.com/
created: '2026-11-07'
description: Expatriation Tax Calculator provides an online tool to estimate the U.S. exit tax for covered expatriates under IRC section 877A. The calculator incorporates the 2026 $910,000 mark‑to‑market exclusion, net‑worth and income thresholds, and offers detailed FAQs on how the tax is computed, who must pay, and payment options. It serves individuals planning expatriation by delivering clear calculations and guidance on the deemed sale of worldwide assets.
image: https://expatriationtaxcalculator.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at expatriationtaxcalculator.com.
  name: Expatriation Tax Calculator MCP Server
  slug: expatriationtaxcalculator-com-mcp-yml
modified: '2026-11-09'
name: Expatriation Tax Calculator
nav: Providers
network: true
overview: 'Expatriation Tax Calculator publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Finance, Tax, Calculator, Expatriation, and US.


  The Expatriation Tax Calculator catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Expatriation Tax Calculator API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 1
  slug: expatriationtaxcalculator-com-rules
security:
- kind: domain-security
  name: Expatriation Tax Calculator Domain Security
  slug: expatriationtaxcalculator-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Expatriation Tax Calculator Vulnerability Disclosure
  slug: expatriationtaxcalculator-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: expatriationtaxcalculator-com
tags:
- Finance
- Tax
- Calculator
- Expatriation
- US
website: https://expatriationtaxcalculator.com/
---
