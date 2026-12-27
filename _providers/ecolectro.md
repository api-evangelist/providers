---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: auth
  href: https://artifacts.apis.io/ecolectro/security/ecolectro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecolectro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ecolectro.com/
- group: company
  title: ''
  type: About
  url: https://ecolectro.com/about-us/
- group: operate
  title: ''
  type: Support
  url: https://ecolectro.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://ecolectro.com/insights-news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ecolectro.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ecolectro-inc-/
- group: other
  href: https://artifacts.apis.io/ecolectro/privacy/ecolectro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ecolectro-privacy-policy.yml
created: '2026-07-17'
description: Ecolectro is an Ithaca, New York materials-science company developing alkaline exchange membrane (AEM) technology for green hydrogen production. Its patented ionomers and membranes combine the low-cost, non-precious-metal chemistry of traditional alkaline electrolysis with the performance and efficiency of PEM electrolyzers, targeting roughly a 78% reduction in electrolyzer stack cost and a 33% reduction in the overall levelized cost of green hydrogen. A Cornell University spin-out backed by Techstars, Ecolectro partners with industrial gas and energy companies to manufacture and deploy its membrane materials at scale. Ecolectro publishes no public API or developer surface; this profile captures its corporate identity and domain security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ecolectro.png
layout: provider
modified: '2026-07-19'
name: Ecolectro
nav: Providers
network: true
overview: 'Ecolectro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Green Hydrogen, Electrolyzers, Clean Energy, and Materials Science.


  Ecolectro''s developer surface includes support, engineering blog, and 6 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.69
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ecolectro/ecolectro-2026-07-25T212759.png
security:
- kind: domain-security
  name: Ecolectro Domain Security
  slug: ecolectro-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: ecolectro
tags:
- Company
- Green Hydrogen
- Electrolyzers
- Clean Energy
- Materials Science
- Hydrogen
- Sustainability
- Cleantech
website: https://ecolectro.com/
---
