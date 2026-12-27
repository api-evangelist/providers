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
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.morelabs.com/blogs/journal.atom
- group: auth
  href: https://artifacts.apis.io/82-labs/security/82-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/82-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://morelabs.com
- group: company
  title: ''
  type: Blog
  url: https://www.morelabs.com/blogs/journal
- group: operate
  title: ''
  type: Support
  url: https://www.morelabs.com/pages/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.morelabs.com/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.morelabs.com/pages/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.morelabs.com/account/login
- group: commercial
  href: https://artifacts.apis.io/82-labs/terms/82-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/82-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/82-labs/privacy/82-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/82-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/82-labs/eligibility/82-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/82-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/82-labs/ai-preferences/82-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/82-labs-ai-preferences.yml
created: '2026-07-17'
description: 82 Labs, Inc. (doing business as More Labs) is a Los Angeles-based, science-backed wellness beverage company founded in 2016 by former Tesla engineer Sisun Lee. More Labs makes functional drink supplements sold direct-to-consumer, including Morning Recovery (hydration and post-alcohol recovery with electrolytes and DHM), Liquid Focus (a nootropic caffeine energy shot), and Dream Well (a melatonin and lemon-balm sleep aid). It is a consumer packaged goods (CPG) and e-commerce business with no public developer API, developer portal, SDKs, or machine-readable API artifacts; it was surfaced as a 500 Global portfolio company. Enrichment on 2026-07-17 confirmed no API surface exists to harvest.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/82-labs.png
layout: provider
modified: '2026-10-06'
name: 82 Labs
nav: Providers
network: true
overview: '82 Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Packaged Goods, Wellness, Beverages, and Supplements.


  82 Labs'' developer surface includes engineering blog, support, signup flow, and 9 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.38
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/82-labs/82-labs-2026-08-07T160716.png
security:
- kind: domain-security
  name: 82 Labs Domain Security
  slug: 82-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 82-labs
tags:
- Company
- Consumer Packaged Goods
- Wellness
- Beverages
- Supplements
- Health
- Direct to Consumer
- E-Commerce
website: https://morelabs.com
---
