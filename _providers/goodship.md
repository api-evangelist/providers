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
- group: company
  title: ''
  type: Blog
  url: https://www.goodship.io/resources
- group: company
  title: ''
  type: BlogRSS
  url: https://www.goodship.io/resources/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.goodship.io/
- group: company
  title: ''
  type: About
  url: https://www.goodship.io/about
- group: company
  title: ''
  type: Blog
  url: https://www.goodship.io/blog
- group: start
  title: ''
  type: Login
  url: https://app.goodship.io/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.goodship.io/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goodship.io/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/goodship-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/goodship-io/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/goodship_io
- group: agent
  href: https://artifacts.apis.io/goodship/llms/goodship-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goodship-llms.txt
- group: auth
  href: https://artifacts.apis.io/goodship/security/goodship-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodship-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/goodship/terms/goodship-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/goodship-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/goodship/privacy/goodship-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/goodship-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/goodship/eligibility/goodship-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/goodship-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/goodship/ai-preferences/goodship-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/goodship-ai-preferences.yml
created: '2026-07-17'
description: GoodShip is a freight orchestration and procurement platform for shippers, brokers, and asset-based carriers. It unifies TMS tender, contract-award, and location data, enriches it with real-time market rates, and layers AI-assisted bid analysis (via its Laney AI transportation analyst), lane- and carrier-level performance analytics, carrier scorecards, and in-app collaboration on top. Teams run mini-bids and full-network RFPs, benchmark spend against the market, and take corrective action without dedicated developer resources. Plug-and-play with major transportation management systems; backed by Bessemer Venture Partners and serving US and Canadian operations.
image: https://cdn.prod.website-files.com/66704ff0b4625541998c42d7/66704ff0b4625541998c4376_GoodShip%20Logo_White%201.svg
layout: provider
modified: '2026-10-06'
name: GoodShip
nav: Providers
network: true
overview: 'GoodShip is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Freight, Logistics, and Transportation.


  GoodShip''s developer surface includes engineering blog and 16 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 14.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.94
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goodship/goodship-2026-07-25T220059.png
security:
- kind: domain-security
  name: GoodShip Domain Security
  slug: goodship-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: goodship
tags:
- Company
- Marketplace
- Freight
- Logistics
- Transportation
- Procurement
- Supply Chain
- Analytics
- Artificial Intelligence
website: https://www.goodship.io/
---
