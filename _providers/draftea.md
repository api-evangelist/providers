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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.draftea.mx
- group: company
  title: ''
  type: Blog
  url: https://www.draftea.mx/blog
- group: operate
  title: ''
  type: Support
  url: https://help.draftea.com/support/home
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.draftea.com/support/home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.draftea.mx/page/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.draftea.mx/page/aviso-de-privacidad
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Drafteame
- group: auth
  href: https://artifacts.apis.io/draftea/security/draftea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/draftea-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/draftea/terms/draftea-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/draftea-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/draftea/privacy/draftea-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/draftea-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/draftea/eligibility/draftea-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/draftea-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/draftea/ai-preferences/draftea-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/draftea-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/draftea/data-license/draftea-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/draftea-data-license.yml
created: '2026-07-17'
description: Draftea is a Mexico-based daily fantasy sports and real-money sports gaming platform, billed as the first daily fantasy sports (DFS) product for the Spanish-speaking world. Fans draft lineups of real athletes across soccer, American football (via an NFL partnership), basketball, baseball, and Formula 1, enter paid contests, and compete against other users for cash prizes rather than against a bookmaker. The company operates in Mexico under regulatory approval (DGAJS/SCEVF/P-06/2005-TER), distributes through native iOS and Android apps, and is backed by Sequoia, Kaszek, Bullpen Capital, Stepstone Group, and Courtside Ventures, along with athlete investors. Draftea is a consumer product company and does not currently publish a public developer API program; this profile captures its public web, support, legal, and open-source engineering surface.
image: https://avatars.githubusercontent.com/u/93108123?v=4
layout: provider
modified: '2026-07-18'
name: Draftea
nav: Providers
network: true
overview: 'Draftea is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fantasy Sports, Daily Fantasy Sports, Sports Betting, and Gaming.


  Draftea''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.77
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
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 11.8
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
screenshot: https://apis.io/screenshots/draftea/draftea-2026-07-25T212334.png
security:
- kind: domain-security
  name: Draftea Domain Security
  slug: draftea-domain-security
  summary_line: TLSv1.3 · HSTS
slug: draftea
tags:
- Company
- Fantasy Sports
- Daily Fantasy Sports
- Sports Betting
- Gaming
- Sports
- Mexico
- Latin America
- Consumer
website: https://www.draftea.mx
---
