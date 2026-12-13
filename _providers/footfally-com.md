---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
api_count: 1
apis:
- description: Footfally API providing retail tools data.
  name: Footfally API
  slug: footfally-api
- baseURL: https://footfally.com
  baseurl_source: declared
  description: 'Footfally (https://footfally.com/): the site''s own MCP server, served from its domain. Footfally: the monthly searches, read from search (a month), served as an agent-callable dataset with its source '
  name: Footfally API API
  slug: footfally-api-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/footfally-com/rules/footfally-com-rules.yml
  title: ''
  type: Spectral
  url: rules/footfally-com-rules.yml
- group: design
  href: https://artifacts.apis.io/footfally-com/vocabulary/footfally-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/footfally-com-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/footfally-com/plans/footfally-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/footfally-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/footfally-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://footfally.com/terms
- group: design
  href: https://artifacts.apis.io/footfally-com/errors/footfally-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/footfally-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/footfally-com/conformance/footfally-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/footfally-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/footfally-com/llms/footfally-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/footfally-com-llms.txt
- group: build
  href: https://artifacts.apis.io/footfally-com/mcp/footfally-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/footfally-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/footfally-com/mcp/footfally-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/footfally-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/footfally-com/well-known/footfally-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/footfally-com-security.txt
- group: auth
  href: https://artifacts.apis.io/footfally-com/well-known/footfally-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/footfally-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/footfally-com/well-known/footfally-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/footfally-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/footfally-com/hosts/footfally-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/footfally-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/footfally-com/vendors/footfally-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/footfally-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://footfally.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://footfally.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://footfally.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://footfally.com/pricing/
- group: auth
  href: https://artifacts.apis.io/footfally-com/security/footfally-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/footfally-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/footfally-com/security/footfally-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/footfally-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://footfally.com/
created: '2026-11-08'
description: Footfally provides free retail store scheduling software, a price calculator, and monthly expense worksheets for independent US retailers. The platform offers three free tools to plan staff rotas against footfall, price lines from cost and markup, and track monthly expenses, with a paid Pro plan at $49 per month for advanced features.
image: https://footfally.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at footfally.com.
  name: Footfally MCP Server
  slug: footfally-com-mcp-yml
modified: '2026-11-09'
name: Footfally
nav: Providers
network: true
overview: 'Footfally publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Retail, Scheduling, Pricing, Expenses, and Software-as-a-Service.


  The Footfally catalog on APIs.io includes 1 Spectral governance ruleset.


  Footfally''s developer surface includes support, pricing, and 20 more developer resources.'
plans:
- name: Footfally Plans Pricing
  plan_count: 2
  slug: footfally-com-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Footfally API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 1
  slug: footfally-com-rules
screenshot: https://apis.io/screenshots/footfally-com/footfally-com-2026-12-08T210407.png
security:
- kind: domain-security
  name: Footfally Domain Security
  slug: footfally-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Footfally Vulnerability Disclosure
  slug: footfally-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: footfally-com
tags:
- Retail
- Scheduling
- Pricing
- Expenses
- Software-as-a-Service
- Company
website: https://footfally.com/
---
