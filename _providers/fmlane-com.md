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
  name: FMlane Agentic Access
  operation_count: 2
  slug: fmlane-com-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: FMlane provides a dataset API via its MCP server.
  name: FMlane API
  slug: fmlane-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/fmlane-com/agentic-access/fmlane-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fmlane-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fmlane-com/plans/fmlane-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fmlane-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fmlane-com/rules/fmlane-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fmlane-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fmlane-com/vocabulary/fmlane-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fmlane-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fmlane-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://fmlane.com/terms
- group: design
  href: https://artifacts.apis.io/fmlane-com/errors/fmlane-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fmlane-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fmlane-com/conformance/fmlane-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fmlane-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fmlane-com/llms/fmlane-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fmlane-com-llms.txt
- group: build
  href: https://artifacts.apis.io/fmlane-com/mcp/fmlane-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fmlane-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fmlane-com/mcp/fmlane-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fmlane-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/fmlane-com/well-known/fmlane-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fmlane-com-security.txt
- group: auth
  href: https://artifacts.apis.io/fmlane-com/well-known/fmlane-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fmlane-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/fmlane-com/well-known/fmlane-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fmlane-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fmlane-com/hosts/fmlane-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fmlane-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fmlane-com/vendors/fmlane-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fmlane-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fmlane.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://fmlane.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fmlane.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://fmlane.com/pricing/
- group: auth
  href: https://artifacts.apis.io/fmlane-com/authentication/fmlane-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fmlane-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fmlane-com/security/fmlane-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fmlane-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fmlane-com/security/fmlane-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fmlane-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fmlane.com/
created: '2026-11-08'
description: FMlane provides cloud‑based facility management software at $24 per month, offering free worksheets for condition assessment, maintenance planning, and preventive maintenance. The platform helps teams track assets, work orders, and export data, with a 14‑day free trial and no credit‑card required.
image: https://fmlane.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at fmlane.com.
  name: FMlane MCP Server
  slug: fmlane-com-mcp-yml
modified: '2026-11-09'
name: FMlane
nav: Providers
network: true
overview: 'FMlane is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Facility Management, Maintenance Software, Condition Assessment, Preventive Maintenance, and Asset Management.


  The FMlane catalog on APIs.io includes 1 Spectral governance ruleset.


  FMlane''s developer surface includes support, pricing, authentication, and 21 more developer resources.'
plans:
- name: FMlane Plans Pricing
  plan_count: 2
  slug: fmlane-com-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: FMlane API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: fmlane-com-rules
screenshot: https://apis.io/screenshots/fmlane-com/fmlane-com-2026-12-08T210259.png
security:
- kind: authentication
  name: FMlane Authentication
  slug: fmlane-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: FMlane Domain Security
  slug: fmlane-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: FMlane Vulnerability Disclosure
  slug: fmlane-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: fmlane-com-dataset-search-workflow
  slug: fmlane-com-dataset-search-workflow
  url: https://artifacts.apis.io/fmlane-com/skills/fmlane-com-dataset-search-workflow.md
slug: fmlane-com
tags:
- Facility Management
- Maintenance Software
- Condition Assessment
- Preventive Maintenance
- Asset Management
- Building Management
website: https://fmlane.com/
---
