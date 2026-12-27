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
  href: https://artifacts.apis.io/supergaming/security/supergaming-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supergaming-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.supergaming.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.supergaming.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.supergaming.com/tos.html
- group: company
  title: ''
  type: LinkedIn
  url: https://in.linkedin.com/company/supg
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/supergamingnpc
- group: commercial
  href: https://artifacts.apis.io/supergaming/terms/supergaming-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/supergaming-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/supergaming/privacy/supergaming-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/supergaming-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/supergaming/eligibility/supergaming-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/supergaming-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/supergaming/ai-preferences/supergaming-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/supergaming-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/supergaming/data-license/supergaming-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/supergaming-data-license.yml
created: '2026-07-17'
description: SuperGaming is a Series B-funded game development studio building multiplayer games "for the next billion players" in emerging markets. Headquartered in Singapore with a studio in Pune, India, the company develops and operates titles including Indus (battle royale), Prime Rush, Prime Rush MENA, SHOWDOWN, MaskGun (110M+ installs), Tower Conquest, and Silly Royale. SuperGaming also runs SuperPlatform, a proprietary real-time multiplayer and live-ops engine that powers its own games and 15+ other titles, and offers publisher services such as co-development, LiveOps-as-a-service, localization, and user acquisition. As of this enrichment pass the company publishes no public developer API, SDK, or developer portal for external developers; SuperPlatform is an internal engine offered through partnerships rather than a self-serve API. This profile was surfaced as a portfolio company of a16z.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/supergaming.png
layout: provider
modified: '2026-07-21'
name: SuperGaming
nav: Providers
network: true
overview: SuperGaming is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Video Games, Game Development, and Multiplayer.
random_paper: 26
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.93
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 10.9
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
screenshot: https://apis.io/screenshots/supergaming/supergaming-2026-09-02T161231.png
security:
- kind: domain-security
  name: SuperGaming Domain Security
  slug: supergaming-domain-security
  summary_line: TLSv1.3 · DMARC
slug: supergaming
tags:
- Company
- Gaming
- Video Games
- Game Development
- Multiplayer
- Live Operations
- Mobile Games
- Emerging Markets
website: https://www.supergaming.com/
---
