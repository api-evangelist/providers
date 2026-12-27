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
  type: Website
  url: https://royal.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://royal.io/legal/tos.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://royal.io/legal/privacy.html
- group: operate
  title: ''
  type: Support
  url: https://royal.io/lda-support.html
- group: auth
  href: https://artifacts.apis.io/royal/security/royal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/royal-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/royal/terms/royal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/royal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/royal/privacy/royal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/royal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/royal/eligibility/royal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/royal-eligibility.yml
created: '2026-07-17'
description: Royal is a music-and-crypto company backed by a16z and Paradigm that originally let fans buy tokenized shares of songs (Limited Digital Assets, or LDAs) so they could earn streaming royalties alongside the artists they support. As of mid-2026 the public site at royal.io states the company is "reinventing itself" and is between products, keeping only its legal pages and LDA support live; it publishes no developer portal, documentation, OpenAPI, SDKs, or public API surface at this time. This profile tracks Royal as an API Evangelist network company and will be enriched further if and when a public API or developer program appears.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/royal.png
layout: provider
modified: '2026-07-21'
name: Royal
nav: Providers
network: true
overview: 'Royal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Royalties, Cryptocurrency, and Web3.


  Royal''s developer surface includes support and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.17
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/royal/royal-2026-09-02T154145.png
security:
- kind: domain-security
  name: Royal Domain Security
  slug: royal-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: royal
tags:
- Company
- Music
- Royalties
- Cryptocurrency
- Web3
- NFT
- Fan Engagement
website: https://royal.io
---
