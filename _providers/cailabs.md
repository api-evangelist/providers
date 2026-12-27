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
- group: other
  href: https://artifacts.apis.io/cailabs/hosts/cailabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cailabs-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cailabs.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.cailabs.com/news/
- group: company
  title: ''
  type: Blog
  url: https://www.cailabs.com/blog/
- group: auth
  href: https://artifacts.apis.io/cailabs/security/cailabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cailabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cailabs.com
- group: other
  href: https://artifacts.apis.io/cailabs/privacy/cailabs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cailabs-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.cailabs.com
  - status: 403
    url: https://equityzen.com/company/cailabs
  reason: no-developer-program
  state: none
created: '2026-10-06'
description: Cailabs designs and manufactures advanced optical ground systems for laser communications, providing line‑of‑sight optical terminals, optical ground stations, and related technologies for aerospace and defense applications. Their portfolio includes laser welding, additive manufacturing, and directed‑energy solutions, serving both government and commercial customers worldwide.
image: https://www.cailabs.com/logo.pngs/heads/main/apis.yml
layout: provider
modified: '2026-10-06'
name: Cailabs
nav: Providers
network: true
overview: 'Cailabs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Defense, Optical Communications, and Laser Technology.


  Cailabs'' developer surface includes engineering blog and 6 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 8.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.48
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cailabs/cailabs-2026-11-03T122957.png
security:
- kind: domain-security
  name: Cailabs Domain Security
  slug: cailabs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cailabs
tags:
- Company
- Aerospace
- Defense
- Optical Communications
- Laser Technology
website: https://www.cailabs.com
---
