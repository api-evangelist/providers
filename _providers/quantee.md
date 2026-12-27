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
api_count: 1
apis:
- description: PricingCenter is Guidewire's insurance pricing software platform offering end-to-end pricing and rating, native PolicyCenter integration, and AI explainability for regulators.
  name: PricingCenter
  slug: pricingcenter
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/quantee/hosts/quantee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quantee-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.guidewire.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.guidewire.com/
- group: auth
  href: https://artifacts.apis.io/quantee/security/quantee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quantee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quantee.ai/
coverage:
  checked: '2026-11-15'
  detail: Provider docs are a JavaScript shell requiring rendering; no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://docs.guidewire.com/cloudProducts/qusar
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: Quantee is a technology company that provides AI-driven data analytics solutions for enterprises. It offers a platform that integrates data ingestion, processing, and visualization, enabling businesses to derive actionable insights from large datasets. The service emphasizes scalability, security, and ease of integration with existing enterprise systems, positioning itself as a modern analytics partner for data-driven decision making.
image: https://edge.sitecorecloud.io/guidewiresodb06-guidewire0f2e-productioncd91-5186/media/images/aa-basic-pages/guidewire-logo--hero-basic-v2--1412w.png
layout: provider
modified: '2026-11-15'
name: Quantee
nav: Providers
network: true
overview: 'Quantee is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Data Analytics, Enterprise, and Platform.


  Quantee''s developer surface includes documentation and 4 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 7.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.45
  coverage:
    artifact_dirs: 5
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 5.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Quantee Domain Security
  slug: quantee-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: quantee
tags:
- Company
- Artificial Intelligence
- Data Analytics
- Enterprise
- Platform
website: https://quantee.ai/
---
