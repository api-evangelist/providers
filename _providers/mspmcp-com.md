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
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Instinct MCP providing market intelligence for MSPs. Documentation is at the provider's docs site.
  name: Instinct MCP API
  slug: instinct-mcp-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/mspmcp-com/llms/mspmcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mspmcp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mspmcp-com/well-known/mspmcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mspmcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mspmcp-com/hosts/mspmcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mspmcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mspmcp-com/vendors/mspmcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mspmcp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcp.mspmcp.com/terms
- group: operate
  title: ''
  type: Support
  url: https://mspmcp.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcp.mspmcp.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mcp.mspmcp.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://mcp.mspmcp.com/docs
- group: auth
  href: https://artifacts.apis.io/mspmcp-com/security/mspmcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mspmcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mspmcp.com/
coverage:
  checked: '2026-11-18'
  detail: Provider docs are public HTML but no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract was found.
  evidence:
  - status: 200
    url: https://mcp.mspmcp.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Instinct MCP provides AI‑driven market intelligence for Managed Service Providers (MSPs). It aggregates firmographic data, technology stacks, maturity scores, and change signals across the English‑speaking world, offering pay‑as‑you‑go access via popular AI assistants like Claude, ChatGPT, Gemini, and Grok. Users can query real‑time insights about any MSP, enabling smarter decisions and automated workflows.
image: https://mspmcp.com/opengraph.png
layout: provider
modified: '2026-11-18'
name: Instinct MCP
nav: Providers
network: true
overview: 'Instinct MCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Market Intelligence, Managed Service, MSP, and Data Analytics.


  Instinct MCP''s developer surface includes support, pricing, documentation, and 8 more developer resources.'
plans:
- name: Instinct MCP Plans Pricing
  plan_count: 0
  slug: mspmcp-com-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 14.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.88
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Instinct MCP Domain Security
  slug: mspmcp-com-domain-security
  summary_line: TLSv1.3
slug: mspmcp-com
tags:
- Artificial Intelligence
- Market Intelligence
- Managed Service
- MSP
- Data Analytics
website: https://mspmcp.com/
---
