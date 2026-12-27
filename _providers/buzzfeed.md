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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.buzzfeed.com
- group: company
  title: ''
  type: About
  url: https://www.buzzfeed.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.buzzfeed.com/index.xml
- group: company
  title: ''
  type: Press
  url: https://www.buzzfeed.com/press
- group: other
  title: ''
  type: Advertising
  url: https://advertise.buzzfeed.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.buzzfeed.com/about/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.buzzfeed.com/about/useragreement
- group: agent
  href: https://artifacts.apis.io/buzzfeed/well-known/buzzfeed-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/buzzfeed-well-known.yml
- group: auth
  href: https://artifacts.apis.io/buzzfeed/well-known/buzzfeed-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/buzzfeed-security.txt
- group: auth
  href: https://artifacts.apis.io/buzzfeed/security/buzzfeed-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/buzzfeed-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.buzzfeed.com/bug-bounty-program
- group: auth
  href: https://artifacts.apis.io/buzzfeed/security/buzzfeed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buzzfeed-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/buzzfeed/llms/buzzfeed-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/buzzfeed-llms.txt
- group: commercial
  href: https://artifacts.apis.io/buzzfeed/terms/buzzfeed-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/buzzfeed-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/buzzfeed/privacy/buzzfeed-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/buzzfeed-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/buzzfeed/eligibility/buzzfeed-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/buzzfeed-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/buzzfeed/ai-preferences/buzzfeed-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/buzzfeed-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/buzzfeed/data-license/buzzfeed-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/buzzfeed-data-license.yml
created: '2026-07-17'
description: 'BuzzFeed Inc. is a digital media company founded in 2006 and headquartered in New York City, best known for its viral entertainment, quizzes, pop-culture coverage, and commerce content. The company operates a portfolio of brands including the flagship BuzzFeed site, the news operation HuffPost, and the food brand Tasty, and produces video, podcasts, and shoppable content across web and social platforms. BuzzFeed is a publicly traded company (Nasdaq: BZFD) and monetizes through advertising, brand partnerships, and commerce. It does not publish a general-purpose public developer API program; its public machine-readable surface consists of content syndication (RSS feeds), an advertising/partnerships business, and a security.txt vulnerability-disclosure program via HackerOne. This profile was added to the API Evangelist network from an a16z portfolio lead and enriched with the provider''s real public surface.'
image: https://www.buzzfeed.com/static-assets/img/buzzfeed_arrow.e86a786d9e5e2250e1ed3e0ec95ba42d.png
layout: provider
modified: '2026-07-18'
name: BuzzFeed
nav: Providers
network: true
overview: 'BuzzFeed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Publishing, News, and Entertainment.


  BuzzFeed''s developer surface includes engineering blog and 17 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 13.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.81
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/buzzfeed/buzzfeed-2026-07-25T204131.png
security:
- kind: domain-security
  name: BuzzFeed Domain Security
  slug: buzzfeed-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BuzzFeed Vulnerability Disclosure
  slug: buzzfeed-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: buzzfeed
tags:
- Company
- Media
- Publishing
- News
- Entertainment
- Content
- Advertising
website: https://www.buzzfeed.com
---
