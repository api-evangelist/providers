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
- group: company
  title: ''
  type: Website
  url: https://www.prismaphotonics.com/
- group: company
  title: ''
  type: Blog
  url: https://www.prismaphotonics.com/media-news/
- group: operate
  title: ''
  type: Support
  url: https://www.prismaphotonics.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prismaphotonics.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prismaphotonics.com/terms-of-use/
- group: auth
  href: https://artifacts.apis.io/prisma-photonics/security/prisma-photonics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prisma-photonics-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/prisma-photonics/terms/prisma-photonics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prisma-photonics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prisma-photonics/privacy/prisma-photonics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prisma-photonics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prisma-photonics/eligibility/prisma-photonics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prisma-photonics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/prisma-photonics/data-license/prisma-photonics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/prisma-photonics-data-license.yml
created: '2026-07-17'
description: Prisma Photonics is an infrastructure-monitoring company that turns existing optical fiber into a continuous sensing network using its Hyper-Scan Fiber-Sensing distributed acoustic sensing technology. The platform measures strain, temperature, pressure, and acoustic signatures at every point along hundreds of kilometers of fiber with sub-meter resolution, and applies AI-driven classification to detect and identify events in real time. It is used to protect and monitor power lines, oil and gas pipelines, perimeters, subsea assets, and smart rail and road infrastructure. Backed by Insight Partners, the company was added to the API Evangelist network as a portfolio lead; as of this enrichment pass it publishes no public API or developer program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prisma-photonics.png
layout: provider
modified: '2026-07-20'
name: Prisma Photonics
nav: Providers
network: true
overview: 'Prisma Photonics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fiber Sensing, Distributed Acoustic Sensing, Infrastructure Monitoring, and Critical Infrastructure.


  Prisma Photonics'' developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 13.2
      score: 7.2
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.28
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prisma-photonics/prisma-photonics-2026-09-02T152044.png
security:
- kind: domain-security
  name: Prisma Photonics Domain Security
  slug: prisma-photonics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: prisma-photonics
tags:
- Company
- Fiber Sensing
- Distributed Acoustic Sensing
- Infrastructure Monitoring
- Critical Infrastructure
- Perimeter Security
- Energy
- Sensors
website: https://www.prismaphotonics.com/
---
