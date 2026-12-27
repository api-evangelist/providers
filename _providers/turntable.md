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
  href: https://artifacts.apis.io/turntable/security/turntable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turntable-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://turntable.fm
- group: company
  title: ''
  type: Website
  url: https://turntablelabs.co
- group: company
  title: ''
  type: Blog
  url: https://hangout.fm/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hangout.fm/terms-and-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hangout.fm/privacy
- group: commercial
  href: https://artifacts.apis.io/turntable/terms/turntable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/turntable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/turntable/privacy/turntable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/turntable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/turntable/eligibility/turntable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/turntable-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/turntable/ai-preferences/turntable-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/turntable-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/turntable/data-license/turntable-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/turntable-data-license.yml
created: '2026-07-17'
description: turntable (Turntable Labs) is a consumer social-music company originally surfaced as a portfolio company of slow-ventures and union-square-ventures. The original Turntable.fm social listening service shut down in 2013 and its domain no longer resolves. The lineage lives on at Turntable Labs, which operates two consumer music products - Hangout (a social music-streaming and group-chat app at hangout.fm / hang.fm) and Turntable (a create-share-and-vibe GenAI music experience). No public API, developer portal, SDKs, or API documentation are published for any of these products - this is a consumer application, not an API provider. Enrichment probes (DNS, HTTP, site fetch) confirmed no developer surface as of 2026-07-21.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/turntable.png
layout: provider
modified: '2026-07-21'
name: turntable
nav: Providers
network: true
overview: 'turntable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Social, Streaming, and Entertainment.


  turntable''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 7.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.54
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/turntable/turntable-2026-09-02T164551.png
security:
- kind: domain-security
  name: turntable Domain Security
  slug: turntable-domain-security
  summary_line: DMARC
slug: turntable
tags:
- Company
- Music
- Social
- Streaming
- Entertainment
- Consumer
- Media
website: https://turntable.fm
---
