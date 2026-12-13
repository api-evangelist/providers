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
- description: API for Farm Grant Deadlines providing grant deadline data via MCP tools.
  name: Farm Grant Deadlines API
  slug: farm-grant-deadlines-api
- baseURL: https://farmgrantdeadlines.co.uk
  baseurl_source: declared
  description: 'Farm Grant Deadlines (https://farmgrantdeadlines.co.uk/): the site''s own MCP server, served from its domain. Farm funding deadline tracker, checked at gov.uk on 15 August 2026: SFI26 Window 1 closes 2'
  name: Farm Grant Deadlines API API
  slug: farm-grant-deadlines-api-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/farmgrantdeadlines-co-uk/rules/farmgrantdeadlines-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/farmgrantdeadlines-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/farmgrantdeadlines-co-uk/vocabulary/farmgrantdeadlines-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/farmgrantdeadlines-co-uk-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://farmgrantdeadlines.co.uk/terms
- group: design
  href: https://artifacts.apis.io/farmgrantdeadlines-co-uk/errors/farmgrantdeadlines-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/farmgrantdeadlines-co-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/farmgrantdeadlines-co-uk/conformance/farmgrantdeadlines-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/farmgrantdeadlines-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/farmgrantdeadlines-co-uk/llms/farmgrantdeadlines-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/farmgrantdeadlines-co-uk-llms.txt
- group: agent
  href: https://artifacts.apis.io/farmgrantdeadlines-co-uk/mcp/farmgrantdeadlines-co-uk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/farmgrantdeadlines-co-uk-mcp.yml
- group: auth
  href: https://artifacts.apis.io/farmgrantdeadlines-co-uk/well-known/farmgrantdeadlines-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/farmgrantdeadlines-co-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/farmgrantdeadlines-co-uk/well-known/farmgrantdeadlines-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/farmgrantdeadlines-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/farmgrantdeadlines-co-uk/hosts/farmgrantdeadlines-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/farmgrantdeadlines-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/farmgrantdeadlines-co-uk/vendors/farmgrantdeadlines-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/farmgrantdeadlines-co-uk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://farmgrantdeadlines.co.uk/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://farmgrantdeadlines.co.uk/privacy/
- group: auth
  href: https://artifacts.apis.io/farmgrantdeadlines-co-uk/security/farmgrantdeadlines-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/farmgrantdeadlines-co-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/farmgrantdeadlines-co-uk/security/farmgrantdeadlines-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farmgrantdeadlines-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://farmgrantdeadlines.co.uk/
created: '2026-11-07'
description: Farm Grant Deadlines provides a real‑time tracker of UK farming grant deadlines, aggregating data from Defra and gov.uk sources. The site lists current open schemes such as SFI26, Capital Grants, Countryside Stewardship, and offers details on eligibility, closing dates, and application guidance for English farmers.
image: https://farmgrantdeadlines.co.uk/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at farmgrantdeadlines.co.uk.
  name: Farm Grant Deadlines MCP Server
  slug: farmgrantdeadlines-co-uk-mcp-yml
modified: '2026-11-09'
name: Farm Grant Deadlines
nav: Providers
network: true
overview: 'Farm Grant Deadlines publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Agriculture, Grants, United Kingdom, Farming, and Public Data.


  The Farm Grant Deadlines catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Farm Grant Deadlines API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 1
  slug: farmgrantdeadlines-co-uk-rules
security:
- kind: domain-security
  name: Farm Grant Deadlines Domain Security
  slug: farmgrantdeadlines-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Farm Grant Deadlines Vulnerability Disclosure
  slug: farmgrantdeadlines-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: farmgrantdeadlines-co-uk
tags:
- Agriculture
- Grants
- United Kingdom
- Farming
- Public Data
- Company
website: https://farmgrantdeadlines.co.uk/
---
