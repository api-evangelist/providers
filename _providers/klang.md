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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The OpenID Connect and OAuth 2.0 provider behind SEED player accounts. Klang publishes no documentation for it; this entry is recorded from the public discovery documents at seed.game and login.seed.g
  name: SEED Identity (OpenID Connect)
  slug: seed-identity
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.klang-games.com/
- group: company
  title: ''
  type: About
  url: https://www.klang-games.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.klang-games.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/klanggames
- group: operate
  title: ''
  type: Support
  url: https://klang-games.eu.theymes.com/hc/en/seed
- group: start
  title: ''
  type: SignUp
  url: https://seed.game/signup
- group: start
  title: ''
  type: Login
  url: https://seed.game/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seed.game/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seed.game/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.seed.game/
- group: design
  href: https://artifacts.apis.io/klang/lifecycle/klang-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/klang-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/klang/authentication/klang-authentication.yml
  title: ''
  type: Authentication
  url: authentication/klang-authentication.yml
- group: auth
  href: https://artifacts.apis.io/klang/scopes/klang-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/klang-scopes.yml
- group: agent
  href: https://artifacts.apis.io/klang/well-known/klang-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/klang-well-known.yml
- group: design
  href: https://artifacts.apis.io/klang/conformance/klang-conformance.yml
  title: ''
  type: Conformance
  url: conformance/klang-conformance.yml
- group: auth
  href: https://artifacts.apis.io/klang/security/klang-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klang-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/klang/llms/klang-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klang-llms.txt
- group: commercial
  href: https://artifacts.apis.io/klang/terms/klang-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/klang-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/klang/privacy/klang-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/klang-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/klang/eligibility/klang-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/klang-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/klang/ai-preferences/klang-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/klang-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/klang/data-license/klang-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/klang-data-license.yml
created: '2026-07-17'
description: 'Klang Games is an entertainment and game development studio headquartered in Berlin, founded in 2013 by three Icelandic co-founders — Mundi Vondi (CEO), Oddur Snær Magnússon (CTO) and Ívar Emilsson (CCO) — several of whom came out of CCP and EVE Online. Its flagship product is SEED, a persistent large-scale MMO society simulator built on Google Cloud, backed by investors including Animoca Brands, Supercell, LEGO Ventures, Anthos Capital, Kingway Capital and Northzone. Klang publishes no developer platform: there is no API documentation, no SDKs and no partner program. The only publicly discoverable machine interface is the OpenID Connect provider behind SEED player accounts, captured in this repo from its discovery documents.'
image: https://images.ctfassets.net/a9xx8dr17bmr/5223oQiDQ5KEJejerjCXXU/52485195787ac411bfc206caab898ea5/Huge-new-MMO-is-Sims-4-Stardew-Valley-and-Star-Citizen-all-in-one-1536x864.jpeg
layout: provider
modified: '2026-07-19'
name: Klang Games
nav: Providers
network: true
overview: 'Klang Games is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Gaming, Game Development, and MMO.


  Klang Games'' developer surface includes engineering blog, support, signup flow, authentication, and 18 more developer resources.'
random_paper: 5
scopes:
- name: Klang Games Scopes
  scope_count: 5
  slug: klang-scopes
  summary_line: 5 scopes · authorizationCode/deviceCode
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 22.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.67
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 24.7
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/klang/klang-2026-07-25T223927.png
security:
- kind: authentication
  name: Klang Games Authentication
  slug: klang-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Klang Games Domain Security
  slug: klang-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: klang
tags:
- Company
- Consumer
- Gaming
- Game Development
- MMO
- Simulation
- Entertainment
- Identity
- Berlin
website: https://www.klang-games.com/
---
