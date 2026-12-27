---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: FilingDesk's AI-agent surface. The server (serverInfo.name "filingdesk-data", version 0.3.0) exposes eight MCP tools over JSON-RPC at https://filingdesk.com/api/mcp covering US LLC formation reference
  name: FilingDesk Data (MCP)
  slug: filingdesk-data-mcp
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/filingdesk-com/plans/filingdesk-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filingdesk-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/filingdesk-com/conventions/filingdesk-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/filingdesk-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/filingdesk-com/conventions/filingdesk-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/filingdesk-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/filingdesk-com/sandbox/filingdesk-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/filingdesk-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/filingdesk-com/authentication/filingdesk-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/filingdesk-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/filingdesk-com/conformance/filingdesk-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/filingdesk-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/filingdesk-com/llms/filingdesk-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/filingdesk-com-llms.txt
- group: other
  href: https://artifacts.apis.io/filingdesk-com/hosts/filingdesk-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/filingdesk-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/filingdesk-com/vendors/filingdesk-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/filingdesk-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/filingdesk-com/security/filingdesk-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filingdesk-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://filingdesk.com/
- group: docs
  title: ''
  type: Documentation
  url: https://filingdesk.com/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://filingdesk.com/how-it-works/
- group: start
  title: ''
  type: SignUp
  url: https://filingdesk.com/start/
- group: commercial
  title: ''
  type: Pricing
  url: https://filingdesk.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://filingdesk.com/contact/
- group: company
  title: ''
  type: About
  url: https://filingdesk.com/about/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://filingdesk.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://filingdesk.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FilingDesk
created: '2026-11-07'
description: FilingDesk is an AI-native LLC formation service that lets founders start a U.S. company by having a plain-English conversation instead of filling out legal forms. One flat price covers the state filing, the EIN, and the operating agreement, with no upsell ladder for registered-agent or compliance add-ons. FilingDesk is live in Wyoming, Florida, and Delaware today, with the rest of the fifty states on the way, and it exposes an MCP endpoint so AI agents can drive the formation flow.
image: https://filingdesk.com/og.png
layout: provider
mcp_servers:
- description: ''
  name: FilingDesk MCP Server
  slug: mcp
modified: '2026-11-07'
name: FilingDesk
nav: Providers
network: true
overview: 'FilingDesk publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include LLC Formation, Business Formation, Company Registration, EIN, and Operating Agreement.


  FilingDesk''s developer surface includes sandbox, authentication, documentation, getting-started guide, signup flow, pricing, support, and 13 more developer resources.'
plans:
- name: FilingDesk Plans Pricing
  plan_count: 2
  slug: filingdesk-com-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: FilingDesk Rate Limits
  slug: filingdesk-com-rate-limits
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 29.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.49
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 30.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FilingDesk Authentication
  slug: filingdesk-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FilingDesk Domain Security
  slug: filingdesk-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: filingdesk-com
tags:
- LLC Formation
- Business Formation
- Company Registration
- EIN
- Operating Agreement
- Registered Agent
- Compliance
- AI Agents
- MCP
- Small Business
website: https://filingdesk.com/
---
