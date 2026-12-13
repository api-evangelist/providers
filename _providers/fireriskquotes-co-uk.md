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
- description: 'What a fire risk assessment company charges: £250–£500 for small, simple premises and £500–£1,000 for medium premises (2026 quotes). The legal duty, and free quotes.'
  name: Fire Risk Quotes API
  slug: fire-risk-quotes-api
- baseURL: https://fireriskquotes.co.uk
  baseurl_source: declared
  description: 'Fire Risk Quotes (https://fireriskquotes.co.uk/): the site''s own MCP server, served from its domain. What a fire risk assessment company charges: £250–£500 for small, simple premises and £500–£1,000 f'
  name: Fire Risk Quotes API API
  slug: fire-risk-quotes-api-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/fireriskquotes-co-uk/rules/fireriskquotes-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/fireriskquotes-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/fireriskquotes-co-uk/vocabulary/fireriskquotes-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fireriskquotes-co-uk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fireriskquotes-co-uk/conformance/fireriskquotes-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fireriskquotes-co-uk-conformance.yml
- group: auth
  title: ''
  type: Security
  url: https://fireriskquotes.co.uk/terms
- group: design
  href: https://artifacts.apis.io/fireriskquotes-co-uk/errors/fireriskquotes-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fireriskquotes-co-uk-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/fireriskquotes-co-uk/llms/fireriskquotes-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fireriskquotes-co-uk-llms.txt
- group: build
  href: https://artifacts.apis.io/fireriskquotes-co-uk/mcp/fireriskquotes-co-uk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fireriskquotes-co-uk-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fireriskquotes-co-uk/mcp/fireriskquotes-co-uk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fireriskquotes-co-uk-mcp.yml
- group: auth
  href: https://artifacts.apis.io/fireriskquotes-co-uk/well-known/fireriskquotes-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fireriskquotes-co-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/fireriskquotes-co-uk/well-known/fireriskquotes-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fireriskquotes-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/fireriskquotes-co-uk/hosts/fireriskquotes-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fireriskquotes-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/fireriskquotes-co-uk/vendors/fireriskquotes-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fireriskquotes-co-uk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fireriskquotes.co.uk/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fireriskquotes.co.uk/privacy/
- group: auth
  href: https://artifacts.apis.io/fireriskquotes-co-uk/security/fireriskquotes-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fireriskquotes-co-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fireriskquotes-co-uk/security/fireriskquotes-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fireriskquotes-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fireriskquotes.co.uk/
created: '2026-11-08'
description: Fire Risk Quotes provides free fire risk assessment quotes for UK premises, detailing typical costs (£250‑£500 for small premises, £500‑£1,000 for medium, higher for large/commercial) and explaining legal duties under the Regulatory Reform (Fire Safety) Order 2005 and subsequent legislation. The service connects users with qualified assessors and is funded by assessor fees, offering transparent pricing and guidance on responsibilities, frequency of reassessment, and compliance requirements.
image: https://fireriskquotes.co.uk/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at fireriskquotes.co.uk.
  name: Fire Risk Quotes MCP Server
  slug: fireriskquotes-co-uk-mcp-yml
modified: '2026-11-09'
name: Fire Risk Quotes
nav: Providers
network: true
overview: 'Fire Risk Quotes publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Fire Risk, United Kingdom, Fire Safety, Assessment, and Quotes.


  The Fire Risk Quotes catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Fire Risk Quotes API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 1
  slug: fireriskquotes-co-uk-rules
security:
- kind: domain-security
  name: Fire Risk Quotes Domain Security
  slug: fireriskquotes-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fire Risk Quotes Vulnerability Disclosure
  slug: fireriskquotes-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fireriskquotes-co-uk
tags:
- Fire Risk
- United Kingdom
- Fire Safety
- Assessment
- Quotes
website: https://fireriskquotes.co.uk/
---
