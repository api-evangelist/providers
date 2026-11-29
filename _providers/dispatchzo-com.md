---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
api_count: 1
apis:
- description: Dispatchzo API providing dataset tools via MCP.
  name: Dispatchzo API
  slug: dispatchzo-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/dispatchzo-com/rules/dispatchzo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/dispatchzo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/dispatchzo-com/errors/dispatchzo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dispatchzo-com-problem-types.yml
- group: commercial
  href: https://artifacts.apis.io/dispatchzo-com/plans/dispatchzo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dispatchzo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dispatchzo-com/vocabulary/dispatchzo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dispatchzo-com-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://dispatchzo.com/terms
- group: design
  href: https://artifacts.apis.io/dispatchzo-com/conformance/dispatchzo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dispatchzo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dispatchzo-com/llms/dispatchzo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dispatchzo-com-llms.txt
- group: build
  href: https://artifacts.apis.io/dispatchzo-com/mcp/dispatchzo-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dispatchzo-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dispatchzo-com/mcp/dispatchzo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dispatchzo-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dispatchzo-com/well-known/dispatchzo-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dispatchzo-com-security.txt
- group: auth
  href: https://artifacts.apis.io/dispatchzo-com/well-known/dispatchzo-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dispatchzo-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/dispatchzo-com/well-known/dispatchzo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dispatchzo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/dispatchzo-com/hosts/dispatchzo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dispatchzo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/dispatchzo-com/vendors/dispatchzo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dispatchzo-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dispatchzo-com/authentication/dispatchzo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dispatchzo-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dispatchzo-com/security/dispatchzo-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dispatchzo-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dispatchzo-com/security/dispatchzo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dispatchzo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dispatchzo.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://dispatchzo.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dispatchzo.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dispatchzo.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://dispatchzo.com/support/
- group: operate
  title: ''
  type: Contact
  url: https://dispatchzo.com/contact/
created: '2026-11-05'
description: Dispatchzo provides field service scheduling and dispatch software that helps businesses manage and coordinate on‑site work. The platform offers tools for scheduling service calls, managing field labor rates, and optimizing dispatch routes. It includes pricing information, datasets for benchmarking, and support resources, aiming to streamline operations for small to medium‑size service companies.
image: https://dispatchzo.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at dispatchzo.com.
  name: Dispatchzo MCP Server
  slug: dispatchzo-com-mcp-yml
modified: '2026-11-09'
name: Dispatchzo
nav: Providers
network: true
overview: 'Dispatchzo publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Field Service Scheduling, Dispatch Software, Small Business Software, and Pricing Tools.


  The Dispatchzo catalog on APIs.io includes 1 Spectral governance ruleset.


  Dispatchzo''s developer surface includes authentication, pricing, support, and 20 more developer resources.'
plans:
- name: Dispatchzo Plans Pricing
  plan_count: 1
  slug: dispatchzo-com-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Dispatchzo API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 1
  slug: dispatchzo-com-rules
security:
- kind: authentication
  name: Dispatchzo Authentication
  slug: dispatchzo-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Dispatchzo Domain Security
  slug: dispatchzo-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Dispatchzo Vulnerability Disclosure
  slug: dispatchzo-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dispatchzo-com
tags:
- Field Service Scheduling
- Dispatch Software
- Small Business Software
- Pricing Tools
website: https://dispatchzo.com/
---
