---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Pandora Developer API provides GraphQL-based access to Pandora's music catalog of over 30 million tracks, stations, podcasts, and playlists. It supports personalized playback, search, user feedbac
  name: Pandora Developer API
  slug: pandora-api
- description: The AdsWizz Domain API is a programmatic audio advertising platform API enabling dynamic ad insertion, campaign management, and audience targeting across streaming radio, podcasts, and digital audio c
  name: AdsWizz Domain API
  slug: adswizz-domain-api
- description: The AdsWizz SDK provides mobile and web integration for audio advertising, supporting VAST-compliant ad tech with companion banner support. Available for iOS (Swift), Android (Kotlin), and Web (JavaSc
  name: AdsWizz SDK
  slug: adswizz-sdk
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/sirius-xm/plans/sirius-xm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sirius-xm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sirius-xm/rate-limits/sirius-xm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sirius-xm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sirius-xm/finops/sirius-xm-finops.yml
  title: ''
  type: FinOps
  url: finops/sirius-xm-finops.yml
- group: other
  title: ''
  type: ConsumerSite
  url: https://www.siriusxm.com/
- group: operate
  title: ''
  type: PressReleases
  url: https://investor.siriusxm.com/news-events/press-releases
- group: other
  title: ''
  type: SECFilings
  url: https://investor.siriusxm.com/financials/sec-filings/
- group: company
  title: ''
  type: Careers
  url: https://careers.siriusxm.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SiriusXM
- group: other
  title: ''
  type: SubsidiaryIndex
  url: https://raw.githubusercontent.com/api-evangelist/sirius-xm/refs/heads/main/apis.yml
- group: auth
  href: https://artifacts.apis.io/sirius-xm/security/sirius-xm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sirius-xm-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/siriusxm
- group: company
  title: ''
  type: Website
  url: https://www.siriusxm.com/
- group: company
  title: ''
  type: Website
  url: https://www.siriusxmmedia.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.pandora.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.pandora.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://www.siriusxm.com/blog/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/SiriusXM
- group: other
  title: ''
  type: AdvertisingPlatform
  url: https://www.siriusxmmedia.com/
- group: other
  title: ''
  type: AdsWizz
  url: https://www.adswizz.com/
- group: docs
  title: ''
  type: AdsWizzDocs
  url: https://docs.adswizz.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.siriusxm.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.siriusxm.com/privacy
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.siriusxm.com/
- group: other
  href: https://artifacts.apis.io/sirius-xm/privacy/sirius-xm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sirius-xm-privacy-policy.yml
created: '2025-01-01'
description: Sirius XM Holdings is the leading audio entertainment company in North America, providing satellite radio, digital streaming, podcast, and advertising services through SiriusXM, Pandora, and AdsWizz brands. The Pandora Developer API enables partners to build personalized music and podcast streaming experiences using GraphQL. AdsWizz, a SiriusXM company, provides programmatic audio advertising APIs for ad insertion, targeting, and measurement across streaming and podcast platforms.
examples:
- key_count: 4
  name: Sirius XM Pandora Search Example
  slug: sirius-xm-pandora-search-example
finops:
- has_sources: true
  method: generated
  name: Sirius XM Finops
  primary_unit: ''
  service_category: Audio Streaming / Advertising
  slug: sirius-xm-finops
  template: false
graphqls:
- description: The Pandora Developer API provides GraphQL-based access to Pandora's music catalog of over 30 million tracks, stations, podcasts, and playlists. It supports personalized playback, search, user feedbac
  name: Sirius XM GraphQL API
  slug: sirius-xm-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sirius-xm.png
json_schemas:
- name: Pandora Station
  property_count: 9
  slug: sirius-xm-station
- name: Pandora Track
  property_count: 9
  slug: sirius-xm-track
json_structures:
- name: Sirius XM Playback Structure
  property_count: 0
  slug: sirius-xm-playback-structure
jsonld:
- class_count: 13
  name: Sirius Xm Context
  property_count: 8
  slug: sirius-xm-context
layout: provider
modified: '2026-05-02'
name: Sirius XM
nav: Providers
network: true
overview: 'Sirius XM is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Audio, Streaming, Radio, Music, and Podcasts.


  The Sirius XM catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sirius XM''s developer surface includes documentation, engineering blog, and 22 more developer resources.'
plans:
- name: Sirius XM Plans Pricing
  plan_count: 1
  slug: sirius-xm-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Sirius XM Rate Limits
  slug: sirius-xm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sirius XM — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: sirius-xm-jsonschema-spectral-rules
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 22.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.07
  coverage:
    artifact_dirs: 16
    catalog_earned: 55.3
    catalog_earned_first_party: 0.0
    catalog_gap: 59.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 22.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sirius-xm/sirius-xm-2026-06-20T193948.png
security:
- kind: domain-security
  name: Sirius XM Domain Security
  slug: sirius-xm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sirius-xm
tags:
- Audio
- Streaming
- Radio
- Music
- Podcasts
- Advertising
- Entertainment
website: https://www.siriusxm.com/
---
