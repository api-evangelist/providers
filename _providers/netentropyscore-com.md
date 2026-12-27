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
- description: NES API provides endpoints for scanning, monitoring, and signal subscription to assess brand consistency and risk.
  name: Net Entropy Score API
  slug: net-entropy-score-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/netentropyscore-com/hosts/netentropyscore-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/netentropyscore-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/netentropyscore-com/vendors/netentropyscore-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/netentropyscore-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://netentropyscore.com/pricing
- group: auth
  href: https://artifacts.apis.io/netentropyscore-com/security/netentropyscore-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netentropyscore-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://netentropyscore.com/
coverage:
  checked: '2026-11-19'
  detail: Pricing page is a JavaScript‑rendered Next.js site with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://netentropyscore.com/pricing
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: Net Entropy Score (NES) provides a consistency layer for brands by measuring customer experience across reviews, surveys, and behavioral signals. It offers free scanning, paid Sentinel monitoring, and Signal subscription to identify variance, churn risk, and brand decay, delivering predicted, review‑inferred, and measured scores to help businesses improve consistency and reduce operational risk.
layout: provider
modified: '2026-11-19'
name: Net Entropy Score
nav: Providers
network: true
overview: 'Net Entropy Score is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Brands, Consistency, Analytics, Software-as-a-Service, and Marketing.


  Net Entropy Score''s developer surface includes pricing and 4 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 7.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.96
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 5.0
  provenance:
    mcp: derived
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
  name: Net Entropy Score Domain Security
  slug: netentropyscore-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: netentropyscore-com
tags:
- Brands
- Consistency
- Analytics
- Software-as-a-Service
- Marketing
website: https://netentropyscore.com/
---
