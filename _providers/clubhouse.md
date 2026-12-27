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
- group: auth
  href: https://artifacts.apis.io/clubhouse/security/clubhouse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clubhouse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clubhouse.com/
- group: operate
  title: ''
  type: Support
  url: https://support.clubhouse.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tos.clubhouse.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.clubhouse.com/
- group: commercial
  href: https://artifacts.apis.io/clubhouse/terms/clubhouse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clubhouse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clubhouse/privacy/clubhouse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clubhouse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clubhouse/eligibility/clubhouse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clubhouse-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clubhouse/ai-preferences/clubhouse-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clubhouse-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clubhouse/data-license/clubhouse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clubhouse-data-license.yml
created: '2026-07-17'
description: Clubhouse (Alpha Exploration Co.) is a social audio application founded in 2020 by Paul Davison and Rohan Seth, backed by Andreessen Horowitz (a16z) and Kindred Ventures. It popularized live "drop-in" audio chat rooms where people gather to talk, listen, and learn in real time across clubs, channels, and scheduled events. Clubhouse ships consumer iOS and Android apps and operates its service on the clubhouse.com / clubhouseapi.com domains. The company does not publish an official, documented public developer API or SDK; the only machine-readable interfaces are third-party, reverse-engineered clients maintained by the community and not endorsed by Alpha Exploration Co. This API Evangelist profile captures the provider's real public surface — website, legal, and support properties plus a live domain-security probe — with no fabricated API artifacts.
image: https://static-assets.clubhouseapi.com/static/img/full_tn_new.bb150f3218ef.png
layout: provider
modified: '2026-07-18'
name: Clubhouse
nav: Providers
network: true
overview: 'Clubhouse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Audio, Social Network, Live Audio, and Voice.


  Clubhouse''s developer surface includes support and 9 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.15
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clubhouse/clubhouse-2026-07-25T205733.png
security:
- kind: domain-security
  name: Clubhouse Domain Security
  slug: clubhouse-domain-security
  summary_line: TLSv1.3 · DMARC
slug: clubhouse
tags:
- Company
- Social Audio
- Social Network
- Live Audio
- Voice
- Communications
- Consumer
- Mobile App
website: https://clubhouse.com/
---
