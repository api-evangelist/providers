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
  band: human-only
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Newsroom
  url: https://www.fan.ai/news
- group: other
  href: https://artifacts.apis.io/fanaiinc/hosts/fanaiinc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fanaiinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/fanaiinc/vendors/fanaiinc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fanaiinc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fanaiinc/security/fanaiinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fanaiinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fan.ai
coverage:
  checked: '2026-12-18'
  detail: OpenAPI endpoints returned HTML pages, showing the documentation is rendered client‑side and no spec could be parsed.
  evidence:
  - status: 200
    url: https://app.fan.ai/openapi.yaml
  - status: 200
    url: https://app.fan.ai/swagger.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: FanAI provides a platform that measures the sales impact of sponsorship investments. It uses proprietary technology combined with a brand’s data, ticket, merchandise, and audience exposure information to show which sponsorship spend drives sales and how to adjust future spend for better results. The service is aimed at brands and marketers seeking to align their marketing strategy with business objectives and optimize revenue.
image: http://static1.squarespace.com/static/6045838febbce066387513e2/t/604f2545b2eba6767a7cec10/1615799624885/FanAI_white.png?format=1500w
layout: provider
modified: '2026-12-01'
name: Fanaiinc
nav: Providers
network: true
overview: Fanaiinc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Sponsorship Attribution, Marketing Measurement, Sales Attribution, and Brand Marketing.
random_paper: 25
score:
  band: minimal
  composite: 2.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.01
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 41.1
    operational_transparency: 0.0
  previous_composite: 2.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fanaiinc Domain Security
  slug: fanaiinc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fanaiinc
tags:
- Sponsorship Attribution
- Marketing Measurement
- Sales Attribution
- Brand Marketing
website: https://fan.ai
---
