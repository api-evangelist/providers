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
  href: https://artifacts.apis.io/axyomcore/security/axyomcore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axyomcore-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://axyomcore.ai/en/news-insights/tag/news
- group: company
  title: ''
  type: BlogRSS
  url: https://axyomcore.ai/en/news-insights/rss.xml
- group: company
  title: ''
  type: Website
  url: https://axyomcore.ai
- group: company
  title: ''
  type: About
  url: https://axyomcore.ai/about-us
- group: operate
  title: ''
  type: Support
  url: https://axyomcore.ai/contact-us
- group: company
  title: ''
  type: Blog
  url: https://axyomcore.ai/en/news-insights
created: '2026-08-17'
description: 'Telecom infrastructure software vendor, styled Axyom.Core, supplying cloud-native 4G and 5G mobile core and RAN network functions (CNFs) that run inside communications service provider networks. Product lines cover 4G core, Femto core, security gateway, RAN and full-MVNO deployments, with Red Hat OpenShift support. Part of Lumine Group following a carve-out from Casa Systems. NO PUBLIC API SURFACE: the company sells into operator networks through RFP and direct engagement, and publishes no developer portal, API documentation, or machine-readable contract. That is an absence of a PUBLIC interface, not an absence of APIs — mobile core network functions are API-driven by construction, but those interfaces reach customers under operator contracts rather than a public developer program.'
layout: provider
modified: '2026-10-06'
name: AxyomCore
nav: Providers
network: true
overview: 'AxyomCore is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, 5G Core, 4G/LTE Core, RAN, and Mobile Network Functions.


  AxyomCore''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 20.4
      score: 2.9
      weight: 0.15
    base: 5.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.71
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 2.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/axyomcore/axyomcore-2026-09-02T144923.png
security:
- kind: domain-security
  name: AxyomCore Domain Security
  slug: axyomcore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: axyomcore
tags:
- Telecommunications
- 5G Core
- 4G/LTE Core
- RAN
- Mobile Network Functions
- Cloud-Native
- Kubernetes
- MVNO
- Network Security
- Telco Infrastructure
website: https://axyomcore.ai
---
