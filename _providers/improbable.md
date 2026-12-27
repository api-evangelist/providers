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
  type: BlogRSS
  url: https://www.improbable.io/news?format=rss
- group: company
  title: ''
  type: Website
  url: https://www.improbable.io/
- group: company
  title: ''
  type: News
  url: https://www.improbable.io/news
- group: operate
  title: ''
  type: Support
  url: https://www.improbable.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.improbable.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.improbable.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/improbable-eng
- group: build
  href: https://artifacts.apis.io/improbable/packages/improbable-packages.yml
  title: ''
  type: Packages
  url: packages/improbable-packages.yml
- group: build
  href: https://artifacts.apis.io/improbable/packages/improbable-packages.yml
  title: ''
  type: SDKs
  url: packages/improbable-packages.yml
- group: auth
  href: https://artifacts.apis.io/improbable/security/improbable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/improbable-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/improbable/terms/improbable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/improbable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/improbable/privacy/improbable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/improbable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/improbable/eligibility/improbable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/improbable-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/improbable/data-license/improbable-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/improbable-data-license.yml
created: '2026-07-17'
description: Improbable (Improbable Worlds Ltd) is a London-based technology company and venture builder. Founded in 2012, it originally built SpatialOS, a distributed simulation and networking platform for large-scale real-time multiplayer games, and later Morpheus / M² (MSquared), a network of interoperable metaverse worlds. Today Improbable operates primarily as a venture builder and capital allocator, partnering with founders to launch and scale companies across AI, Web3 and the metaverse. It is backed by Andreessen Horowitz (a16z) and the SoftBank Vision Fund. Its historical developer surface centered on the SpatialOS Platform SDK, Worker SDK and the `spatial` CLI (distributed via NuGet), plus the improbable-eng and spatialos GitHub organizations; the standalone documentation, status and IMS subdomains have since been retired as the company pivoted away from a standalone developer platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/improbable.png
layout: provider
modified: '2026-10-06'
name: Improbable
nav: Providers
network: true
overview: 'Improbable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Venture Builder, Metaverse, Gaming, and Simulation.


  Improbable''s developer surface includes product news, support, and 12 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.24
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/improbable/improbable-2026-07-25T222202.png
security:
- kind: domain-security
  name: Improbable Domain Security
  slug: improbable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: improbable
tags:
- Company
- Venture Builder
- Metaverse
- Gaming
- Simulation
- Multiplayer
- Web3
- Infrastructure
- SDK
- London
website: https://www.improbable.io/
---
