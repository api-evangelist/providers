---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: burdenrateledger-com Agentic Access
  operation_count: 9
  slug: burdenrateledger-com-agentic-access
  summary_line: 9 operations · 7 acting
api_count: 1
apis:
- baseURL: https://burdenrateledger.com
  baseurl_source: declared
  description: dataset
  name: burdenrateledger-com Dataset API
  phrasing_intents:
  - id: dataset_columns
    intent: Describe the BurdenRateLedger dataset schema
    question: What columns does the BurdenRateLedger dataset have, and which are numeric?
  - id: dataset_search
    intent: Search BurdenRateLedger for a term
    question: Which tools in BurdenRateLedger had a search demand containing a given term?
  - id: dataset_row
    intent: Look up a row by column value
    question: What does BurdenRateLedger say about a tool whose column matches a value exactly?
  - id: dataset_compare
    intent: Compare several values in a column
    question: How do BurdenRateLedger search demands compare for a list of tools?
  - id: dataset_stats
    intent: Get summary stats for a numeric column
    question: What is the mean, median and sum of a numeric column in BurdenRateLedger?
  - id: dataset_top
    intent: Rank rows by a numeric column
    question: Which tools have the highest search demand in BurdenRateLedger?
  - id: dataset_provenance
    intent: Get data source and citation for BurdenRateLedger
    question: Where does the BurdenRateLedger data come from and how should it be cited?
  phrasing_ops: 7
  slug: burdenrateledger-com-dataset-api
- baseURL: https://burdenrateledger.com
  baseurl_source: declared
  conformant_ops: 0
  description: The mcp API from burdenrateledger-com — 1 operation(s) for mcp.
  name: burdenrateledger-com MCP API
  phrasing_intents:
  - id: mcp
    intent: Call tools over MCP
    question: How do I call tools through the MCP server?
  - id: mcpCard
    intent: Describe the MCP server and how to connect
    question: What does this MCP server do and how do I connect to it?
  phrasing_ops: 2
  slug: burdenrateledger-com-mcp-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/burdenrateledger-com/capabilities/burdenrateledger-com-capability-edges.yml
  title: burdenrateledger-com Business Capability Map
  type: CapabilityMap
  url: capabilities/burdenrateledger-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/burdenrateledger-com/agentic-access/burdenrateledger-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/burdenrateledger-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/burdenrateledger-com/plans/burdenrateledger-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/burdenrateledger-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/burdenrateledger-com/rules/burdenrateledger-com-rules.yml
  title: ''
  type: Spectral
  url: rules/burdenrateledger-com-rules.yml
- group: design
  href: https://artifacts.apis.io/burdenrateledger-com/vocabulary/burdenrateledger-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/burdenrateledger-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/burdenrateledger-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://burdenrateledger.com/terms
- group: auth
  href: https://artifacts.apis.io/burdenrateledger-com/authentication/burdenrateledger-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/burdenrateledger-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/burdenrateledger-com/errors/burdenrateledger-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/burdenrateledger-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/burdenrateledger-com/conformance/burdenrateledger-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/burdenrateledger-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/burdenrateledger-com/llms/burdenrateledger-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/burdenrateledger-com-llms.txt
- group: build
  href: https://artifacts.apis.io/burdenrateledger-com/mcp/burdenrateledger-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/burdenrateledger-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/burdenrateledger-com/mcp/burdenrateledger-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/burdenrateledger-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/burdenrateledger-com/well-known/burdenrateledger-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/burdenrateledger-com-security.txt
- group: auth
  href: https://artifacts.apis.io/burdenrateledger-com/well-known/burdenrateledger-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/burdenrateledger-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/burdenrateledger-com/well-known/burdenrateledger-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/burdenrateledger-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/burdenrateledger-com/hosts/burdenrateledger-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/burdenrateledger-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/burdenrateledger-com/vendors/burdenrateledger-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/burdenrateledger-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/burdenrateledger-com/packages/burdenrateledger-com-packages.yml
  title: ''
  type: SDKs
  url: packages/burdenrateledger-com-packages.yml
- group: build
  href: https://artifacts.apis.io/burdenrateledger-com/packages/burdenrateledger-com-packages.yml
  title: ''
  type: Packages
  url: packages/burdenrateledger-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/burdenrateledger-com/security/burdenrateledger-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/burdenrateledger-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/burdenrateledger-com/security/burdenrateledger-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/burdenrateledger-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://burdenrateledger.com/
- group: docs
  title: ''
  type: Documentation
  url: https://burdenrateledger.com/tools/
- group: docs
  title: ''
  type: APIReference
  url: https://burdenrateledger.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://burdenrateledger.com/about/
- group: operate
  title: ''
  type: Support
  url: https://burdenrateledger.com/contact/
- group: commercial
  title: ''
  type: Pricing
  url: https://burdenrateledger.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://burdenrateledger.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://burdenrateledger.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/burdenrateledger-com/terms/burdenrateledger-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/burdenrateledger-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/burdenrateledger-com/privacy/burdenrateledger-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/burdenrateledger-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/burdenrateledger-com/eligibility/burdenrateledger-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/burdenrateledger-com-eligibility.yml
created: '2026-10-29'
description: 'BurdenRateLedger provides three free labor cost tools for small employers: a labor burden calculator that adds payroll taxes and benefits to an hourly wage, a labor percentage calculator that relates labor cost to revenue, and a construction crew cost calculator for job pricing. The tools are free forever, while the Pro plan adds a ledger to store loaded rates, crew hours, and labor pricing with branding and export capabilities. Built for small employers pricing a crew, the service offers no account, no card, and no sign‑up required.'
finops:
- has_sources: true
  method: derived
  name: burdenrateledger-com Finops
  primary_unit: ''
  service_category: ''
  slug: burdenrateledger-com-finops
  template: true
image: https://burdenrateledger.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at burdenrateledger.com.
  name: burdenrateledger-com MCP Server
  slug: burdenrateledger-com-mcp-yml
modified: '2026-11-09'
name: burdenrateledger-com
nav: Providers
network: true
overview: 'burdenrateledger-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Dataset API and MCP API. Tagged areas include Company, Labor, Calculator, and Small Business.


  The burdenrateledger-com catalog on APIs.io includes 1 Spectral governance ruleset.


  burdenrateledger-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, and 27 more developer resources.'
plans:
- name: burdenrateledger-com Plans Pricing
  plan_count: 2
  slug: burdenrateledger-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: burdenrateledger-com Rate Limits
  slug: burdenrateledger-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: burdenrateledger-com API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: burdenrateledger-com-rules
screenshot: https://apis.io/screenshots/burdenrateledger-com/burdenrateledger-com-2026-11-03T122757.png
security:
- kind: authentication
  name: burdenrateledger-com Authentication
  slug: burdenrateledger-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: burdenrateledger-com Domain Security
  slug: burdenrateledger-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: burdenrateledger-com Vulnerability Disclosure
  slug: burdenrateledger-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 6
skills:
- name: dataset-columns
  slug: burdenrateledger-com-dataset-columns
  url: https://artifacts.apis.io/burdenrateledger-com/skills/burdenrateledger-com-dataset-columns.md
- name: dataset-compare
  slug: burdenrateledger-com-dataset-compare
  url: https://artifacts.apis.io/burdenrateledger-com/skills/burdenrateledger-com-dataset-compare.md
- name: dataset-row
  slug: burdenrateledger-com-dataset-row
  url: https://artifacts.apis.io/burdenrateledger-com/skills/burdenrateledger-com-dataset-row.md
- name: dataset-search
  slug: burdenrateledger-com-dataset-search
  url: https://artifacts.apis.io/burdenrateledger-com/skills/burdenrateledger-com-dataset-search.md
- name: dataset-stats
  slug: burdenrateledger-com-dataset-stats
  url: https://artifacts.apis.io/burdenrateledger-com/skills/burdenrateledger-com-dataset-stats.md
- name: dataset-top
  slug: burdenrateledger-com-dataset-top
  url: https://artifacts.apis.io/burdenrateledger-com/skills/burdenrateledger-com-dataset-top.md
slug: burdenrateledger-com
tags:
- Company
- Labor
- Calculator
- Small Business
website: https://burdenrateledger.com/
---
