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
  href: https://artifacts.apis.io/homa-games/security/homa-games-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homa-games-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.homagames.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.homagames.com/homa-lab
- group: docs
  title: ''
  type: Documentation
  url: https://sdk.homagames.com/docs/legacy/homa-belly-settings/main.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.homagames.com/homa-lab/homa-sdk
- group: build
  href: https://artifacts.apis.io/homa-games/packages/homa-games-packages.yml
  title: ''
  type: SDKs
  url: packages/homa-games-packages.yml
- group: build
  href: https://artifacts.apis.io/homa-games/packages/homa-games-packages.yml
  title: ''
  type: Packages
  url: packages/homa-games-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.homagames.com/knowledge/homa-belly-sdk
- group: company
  title: ''
  type: Blog
  url: https://www.homagames.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/homagames
- group: start
  title: ''
  type: SignUp
  url: https://lab-v2.homagames.com/registration
- group: start
  title: ''
  type: Login
  url: https://lab-v2.homagames.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.homagames.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.homagames.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/homa-games/llms/homa-games-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/homa-games-llms.txt
- group: commercial
  href: https://artifacts.apis.io/homa-games/terms/homa-games-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/homa-games-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/homa-games/privacy/homa-games-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/homa-games-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/homa-games/eligibility/homa-games-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/homa-games-eligibility.yml
created: '2026-07-17'
description: Homa Games is a global mobile game developer and publisher headquartered in Paris, France, and backed by Northzone. Through its Homa Lab platform the company pairs data-driven tooling with creative expertise to help studios build commercially successful hyper-casual and hybrid-casual games, having worked with more than 1,000 studios to ship 80+ titles that have surpassed one billion downloads. Its developer surface centers on the Homa SDK (Homa Belly), a no-code Unity meta-SDK that bundles user consent, analytics, ad mediation, attribution and A/B ("N-testing") tooling, alongside Homa Lab modules for market watching, ideation, creative testing, analytics and the Homa Academy. Added to the API Evangelist network as a Northzone portfolio company and enriched here with its published developer-surface link properties and a domain-security profile; Homa exposes an SDK and developer platform rather than a public REST API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/homa-games.png
layout: provider
modified: '2026-07-19'
name: Homa Games
nav: Providers
network: true
overview: 'Homa Games is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Gaming, Mobile Games, and Game Development.


  Homa Games'' developer surface includes documentation, getting-started guide, support, engineering blog, signup flow, and 13 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 19.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.94
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 18.9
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
screenshot: https://apis.io/screenshots/homa-games/homa-games-2026-07-25T221325.png
security:
- kind: domain-security
  name: Homa Games Domain Security
  slug: homa-games-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: homa-games
tags:
- Company
- Consumer
- Gaming
- Mobile Games
- Game Development
- SDK
- Unity
- Publishing
- Analytics
website: https://www.homagames.com
---
