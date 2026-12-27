---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The BAXUS backend service (NestJS) that powers the marketplace and BoozApp: bottle and listing search, marketplace listings, and user "bar" collections. Undocumented public/read endpoints are evidence'
  name: BAXUS API (BoozApp / Marketplace)
  slug: baxus-api-boozapp-marketplace
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/baxus/rate-limits/baxus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/baxus-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://baxus.co
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BAXUSNFT
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.baxus.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.baxus.co/termsconditions
- group: start
  title: ''
  type: Login
  url: https://www.baxus.co/login
- group: auth
  href: https://artifacts.apis.io/baxus/security/baxus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baxus-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/baxus/llms/baxus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/baxus-llms.txt
- group: commercial
  href: https://artifacts.apis.io/baxus/terms/baxus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/baxus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/baxus/privacy/baxus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/baxus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/baxus/eligibility/baxus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/baxus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/baxus/ai-preferences/baxus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/baxus-ai-preferences.yml
created: '2026-07-17'
description: BAXUS is a peer-to-peer marketplace for buying, selling, trading, and storing fine and rare wine and spirits, built on the Solana blockchain. Founded in 2021 by Tzvi Wiesel and based in Woodland Park, New Jersey, BAXUS authenticates physical bottles and holds them in climate-controlled vaults, then tokenizes each as an NFT that serves as a digital certificate of ownership and provenance. Beyond the marketplace and Vault, BAXUS operates the BoozApp collection app, an open-source AI whiskey sommelier agent (BOB), and Whisky-Goggles AI bottle recognition. Its backend API at services.baxus.co powers bottle search, marketplace listings, and user bar collections. Backed by Multicoin Capital.
image: https://www.baxus.co/assets/icons/baxus_gold.svg
layout: provider
modified: '2026-07-18'
name: Baxus
nav: Providers
network: true
overview: Baxus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Blockchain, Solana, and NFT.
random_paper: 27
rate_limits:
- limit_count: 1
  name: Baxus Rate Limits
  slug: baxus-rate-limits
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 18.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.67
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/baxus/baxus-2026-07-25T202441.png
security:
- kind: domain-security
  name: Baxus Domain Security
  slug: baxus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: baxus
tags:
- Company
- Web3
- Blockchain
- Solana
- NFT
- Spirits
- Wine
- Whiskey
- Marketplace
- Collectibles
website: https://baxus.co
---
