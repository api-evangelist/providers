---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 11.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Truo personal finance assistant API as described in the documentation.
  name: Truo API
  slug: truo-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/truo-com-au/plans/truo-com-au-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/truo-com-au-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/truo-com-au/llms/truo-com-au-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truo-com-au-llms.txt
- group: agent
  href: https://artifacts.apis.io/truo-com-au/mcp/truo-com-au-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/truo-com-au-mcp.yml
- group: auth
  href: https://artifacts.apis.io/truo-com-au/well-known/truo-com-au-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/truo-com-au-security.txt
- group: agent
  href: https://artifacts.apis.io/truo-com-au/well-known/truo-com-au-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/truo-com-au-well-known.yml
- group: other
  href: https://artifacts.apis.io/truo-com-au/hosts/truo-com-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/truo-com-au-hosts.yml
- group: other
  href: https://artifacts.apis.io/truo-com-au/vendors/truo-com-au-vendors.yml
  title: ''
  type: Vendors
  url: vendors/truo-com-au-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://truo.com.au/trust
- group: auth
  title: ''
  type: Security
  url: https://truo.com.au/security
- group: company
  title: ''
  type: Newsroom
  url: https://truo.com.au/press
- group: start
  title: ''
  type: Login
  url: https://app.truo.com.au/login
- group: auth
  href: https://artifacts.apis.io/truo-com-au/security/truo-com-au-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/truo-com-au-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/truo-com-au/security/truo-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truo-com-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://truo.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://truo.com.au/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://truo.com.au/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://truo.com.au/privacy
- group: operate
  title: ''
  type: Support
  url: https://truo.com.au/support
- group: commercial
  title: ''
  type: Pricing
  url: https://truo.com.au/facts
coverage:
  checked: '2026-11-27'
  detail: Documentation is publicly accessible but provides no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract.
  evidence:
  - status: 200
    url: https://truo.com.au/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Truo, operated by NTWRK Pty Ltd, offers Australian households an AI-powered personal finance assistant that connects to users' bank accounts and uses Claude or ChatGPT to answer questions about spending, budgeting, and financial insights. The service provides a demo, a 7‑day free trial, and subscription plans at $14.95 per month or $149 per year. Truo emphasizes data privacy, storing bank data in Sydney, and complies with Australian regulations.
image: https://truo.com.au/og.png?v=3
layout: provider
mcp_servers:
- description: Remote MCP server at connect.truo.com.au.
  name: NTWRK Pty Ltd MCP Server
  slug: truo-com-au-mcp-yml
modified: '2026-11-27'
name: NTWRK Pty Ltd
nav: Providers
network: true
overview: 'NTWRK Pty Ltd is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  NTWRK Pty Ltd''s developer surface includes documentation, support, pricing, and 16 more developer resources.'
plans:
- name: NTWRK Pty Ltd Plans Pricing
  plan_count: 1
  slug: truo-com-au-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 22.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.5
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 70.0
    operational_transparency: 9.5
  previous_composite: 24.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NTWRK Pty Ltd Domain Security
  slug: truo-com-au-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: NTWRK Pty Ltd Vulnerability Disclosure
  slug: truo-com-au-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: truo-com-au
tags:
- Company
website: https://truo.com.au/
---
