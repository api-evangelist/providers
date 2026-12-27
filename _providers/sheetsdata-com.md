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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/sheetsdata-com/plans/sheetsdata-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sheetsdata-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sheetsdata-com/llms/sheetsdata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sheetsdata-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/sheetsdata-com/well-known/sheetsdata-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sheetsdata-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sheetsdata-com/hosts/sheetsdata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sheetsdata-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://sheetsdata.com/login
- group: auth
  href: https://artifacts.apis.io/sheetsdata-com/security/sheetsdata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sheetsdata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sheetsdata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sheetsdata.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.sheetsdata.com/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://sheetsdata.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://sheetsdata.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://sheetsdata.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sheetsdata.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sheetsdata.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://sheetsdata.com/help
coverage:
  checked: '2026-11-24'
  detail: Documentation pages are rendered via JavaScript, preventing machine-readable spec extraction.
  evidence:
  - status: 200
    url: https://sheetsdata.com/help
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: SheetsData provides component datasheets for electronic parts via an AI agent, accessible through the MCP protocol. Users can query specifications, pinouts, ratings, and other details of parts from manufacturers like Texas Instruments. The service offers a free tier with limited usage and paid plans for higher volume, supporting integration with Claude, Cursor, VS Code, and other AI tools. It includes a parts catalog, pricing information, and a developer portal for API access.
image: https://sheetsdata.com/opengraph-image?5ce00cde35975f9c
layout: provider
modified: '2026-11-24'
name: SheetsData
nav: Providers
network: true
overview: 'SheetsData is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Electronics, Datasheets, and MCP.


  SheetsData''s developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, support, and 9 more developer resources.'
plans:
- name: SheetsData Plans Pricing
  plan_count: 3
  slug: sheetsdata-com-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 24.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.18
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.4
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SheetsData Domain Security
  slug: sheetsdata-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sheetsdata-com
tags:
- Company
- Artificial Intelligence
- Electronics
- Datasheets
- MCP
website: https://sheetsdata.com/
---
