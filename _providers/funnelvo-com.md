---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Funnelvo Agentic Access
  operation_count: 1
  slug: funnelvo-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Funnelvo provides dataset tools via its MCP server.
  name: Funnelvo API
  slug: funnelvo-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/funnelvo-com/agentic-access/funnelvo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/funnelvo-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/funnelvo-com/plans/funnelvo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/funnelvo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/funnelvo-com/rules/funnelvo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/funnelvo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/funnelvo-com/vocabulary/funnelvo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/funnelvo-com-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://funnelvo.com/terms
- group: design
  href: https://artifacts.apis.io/funnelvo-com/errors/funnelvo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/funnelvo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/funnelvo-com/conformance/funnelvo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/funnelvo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/funnelvo-com/llms/funnelvo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/funnelvo-com-llms.txt
- group: build
  href: https://artifacts.apis.io/funnelvo-com/mcp/funnelvo-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/funnelvo-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/funnelvo-com/mcp/funnelvo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/funnelvo-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/funnelvo-com/well-known/funnelvo-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/funnelvo-com-security.txt
- group: auth
  href: https://artifacts.apis.io/funnelvo-com/well-known/funnelvo-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/funnelvo-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/funnelvo-com/well-known/funnelvo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/funnelvo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/funnelvo-com/hosts/funnelvo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/funnelvo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/funnelvo-com/vendors/funnelvo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/funnelvo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://funnelvo.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://funnelvo.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://funnelvo.com/privacy/
- group: auth
  href: https://artifacts.apis.io/funnelvo-com/authentication/funnelvo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/funnelvo-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/funnelvo-com/security/funnelvo-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/funnelvo-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/funnelvo-com/security/funnelvo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/funnelvo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://funnelvo.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://funnelvo.com/pricing/
- group: operate
  title: ''
  type: Contact
  url: https://funnelvo.com/contact/
created: '2026-11-09'
description: Funnelvo provides free email marketing sheets and tools that help small businesses understand platform costs, list growth, send frequency, KPIs, and the lead‑to‑customer journey. It offers twelve downloadable sheets covering email marketing platforms, marketing intelligence tools, all‑in‑one platforms, lead generation, customer journey, cost analysis, KPI tracking, calendar planning, audits, lead lists, automation, and budgeting, with a paid plan for unlimited contacts and exports.
image: https://funnelvo.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at funnelvo.com.
  name: Funnelvo MCP Server
  slug: funnelvo-com-mcp-yml
modified: '2026-11-09'
name: Funnelvo
nav: Providers
network: true
overview: 'Funnelvo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email Marketing, Software-as-a-Service, Small Business, and Marketing.


  The Funnelvo catalog on APIs.io includes 1 Spectral governance ruleset.


  Funnelvo''s developer surface includes support, authentication, pricing, and 21 more developer resources.'
plans:
- name: Funnelvo Plans Pricing
  plan_count: 2
  slug: funnelvo-com-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Funnelvo API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: funnelvo-com-rules
screenshot: https://apis.io/screenshots/funnelvo-com/funnelvo-com-2026-12-08T211059.png
security:
- kind: authentication
  name: Funnelvo Authentication
  slug: funnelvo-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Funnelvo Domain Security
  slug: funnelvo-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Funnelvo Vulnerability Disclosure
  slug: funnelvo-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: funnelvo-com
tags:
- Email Marketing
- Software-as-a-Service
- Small Business
- Marketing
website: https://funnelvo.com/
---
