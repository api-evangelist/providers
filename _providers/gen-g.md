---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/gen-g/security/gen-g-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gen-g-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://geng.gg/pages/news
- group: company
  title: ''
  type: Website
  url: https://geng.gg/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://geng.gg/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://geng.gg/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/gen-g/well-known/gen-g-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gen-g-well-known.yml
- group: auth
  href: https://artifacts.apis.io/gen-g/authentication/gen-g-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gen-g-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gen-g/scopes/gen-g-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gen-g-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/gen-g/terms/gen-g-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gen-g-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gen-g/privacy/gen-g-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gen-g-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gen-g/eligibility/gen-g-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gen-g-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gen-g/ai-preferences/gen-g-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gen-g-ai-preferences.yml
created: '2026-07-17'
description: Gen.G is a global esports organization founded in 2017 (originally KSV eSports) that connects the United States and Asia, operating from Los Angeles, Seoul, and Shanghai. It fields professional teams across League of Legends, Valorant, PUBG, Counter-Strike 2, Rocket League, Fortnite, Brawl Stars, Honor of Kings, Mobile Legends, NBA 2K, Overwatch, Rainbow Six Siege, and EA FC, and runs a youth esports academy program alongside merchandise and fan-engagement businesses. Backed by Canaan Partners among other investors, Gen.G was valued at roughly $250 million as of 2022. It is a consumer esports brand and merchandise operator with a Shopify-based storefront; it publishes no public developer API, so this profile carries company identity only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gen-g.png
layout: provider
modified: '2026-10-06'
name: Gen.G
nav: Providers
network: true
overview: 'Gen.G is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Esports, Gaming, Entertainment, and Sports.


  Gen.G''s developer surface includes engineering blog, authentication, and 10 more developer resources.'
random_paper: 22
scopes:
- name: Gen.G Scopes
  scope_count: 4
  slug: gen-g-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.7
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gen-g/gen-g-2026-08-07T165610.png
security:
- kind: authentication
  name: Gen.G Authentication
  slug: gen-g-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Gen.G Domain Security
  slug: gen-g-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gen-g
tags:
- Company
- Esports
- Gaming
- Entertainment
- Sports
- Media
- Consumer
website: https://geng.gg/
---
