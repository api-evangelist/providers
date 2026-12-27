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
  href: https://artifacts.apis.io/baton-market/security/baton-market-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baton-market-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.baton.com/
- group: company
  title: ''
  type: About
  url: https://www.baton.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://www.baton.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.baton.com/resources
- group: start
  title: ''
  type: SignUp
  url: https://www.baton.com/market/signup
- group: start
  title: ''
  type: Login
  url: https://www.baton.com/market/login
- group: operate
  title: ''
  type: Support
  url: https://baton.frontkb.com/en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.baton.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.baton.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Baton-Market
- group: commercial
  href: https://artifacts.apis.io/baton-market/terms/baton-market-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/baton-market-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/baton-market/eligibility/baton-market-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/baton-market-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/baton-market/ai-preferences/baton-market-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/baton-market-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/baton-market/data-license/baton-market-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/baton-market-data-license.yml
created: '2026-07-17'
description: Baton Market (baton.com) is a modern online marketplace and technology-driven business brokerage for buying and selling small businesses. It combines self-serve business listings with M&A brokerage support, data-driven business valuations fueled by real financial data pulled from accounting systems, buyer discovery and matching, NDA and deal workflows, and closing support. The company positions itself as a lower-cost, faster alternative to traditional brokers, with the claim that most of its listings close at roughly half the cost of a conventional broker. Baton is backed by Bloomberg Beta. Baton Market has no publicly documented API, developer portal, or SDKs at this time; this profile captures its public web, identity, and security surface.
image: https://images.ctfassets.net/p2zgtwwed5ac/1ydIwQBucbvoBW6yfMt02r/5e572dcdf3e364285c522dedf73f9efd/Social_Thumb.webp
layout: provider
modified: '2026-07-18'
name: Baton Market
nav: Providers
network: true
overview: 'Baton Market is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Business Brokerage, Mergers and Acquisitions, and Small Business.


  Baton Market''s developer surface includes pricing, engineering blog, signup flow, support, and 11 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.1
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 16.1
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
screenshot: https://apis.io/screenshots/baton-market/baton-market-2026-07-25T202434.png
security:
- kind: domain-security
  name: Baton Market Domain Security
  slug: baton-market-domain-security
  summary_line: TLSv1.3 · DMARC
slug: baton-market
tags:
- Company
- Marketplace
- Business Brokerage
- Mergers and Acquisitions
- Small Business
- Business Valuation
- Business For Sale
- Deal Flow
website: https://www.baton.com/
---
