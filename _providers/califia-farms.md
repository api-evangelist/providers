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
  href: https://artifacts.apis.io/califia-farms/security/califia-farms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/califia-farms-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/califia-farms/llms/califia-farms-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/califia-farms-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.califiafarms.com/
- group: operate
  title: ''
  type: Support
  url: https://www.califiafarms.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.califiafarms.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.califiafarms.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Califia-Farms
- group: company
  title: ''
  type: Press
  url: https://www.califiafarms.com/press/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/califia-farms-stock
- group: commercial
  href: https://artifacts.apis.io/califia-farms/terms/califia-farms-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/califia-farms-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/califia-farms/privacy/califia-farms-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/califia-farms-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/califia-farms/eligibility/califia-farms-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/califia-farms-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/califia-farms/ai-preferences/califia-farms-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/califia-farms-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/califia-farms/data-license/califia-farms-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/califia-farms-data-license.yml
coverage:
  checked: '2026-08-08'
  detail: Califia Farms is a plant-based beverage manufacturer whose only public web presence is a Gatsby marketing and recipe site on Netlify; api., developer., developers. and docs.califiafarms.com do not resolve in DNS at all, and the company GitHub organization has zero public repositories.
  evidence:
  - status: 404
    url: https://www.califiafarms.com/openapi.json
  - status: 404
    url: https://www.califiafarms.com/.well-known/agent-card.json
  - status: 404
    url: https://www.califiafarms.com/llms.txt
  - status: 404
    url: https://www.califiafarms.co.uk/.well-known/security.txt
  - status: 200
    url: https://api.github.com/orgs/califia-farms
  reason: not-a-software-company
  state: none
created: '2026-08-08'
description: Califia Farms, LLC is a Los Angeles, California based plant-based beverage company founded in 2010 by Greg Steltenpohl and named for the mythical Queen Califia. It manufactures and distributes non-dairy oatmilks, almondmilks and organic soymilks, coffee creamers, barista blends, cold brew coffees and teas, and ready-to-drink creamy refreshers, sold through grocery retail, foodservice distribution and direct-to-consumer channels across North America and Europe. Its public web presence is a marketing, recipe and where-to-buy site built on Gatsby and hosted on Netlify; the company publishes no developer program, no API documentation, and no machine-readable API contract.
image: https://avatars.githubusercontent.com/u/101840768?v=4
layout: provider
modified: '2026-08-08'
name: Califia Farms
nav: Providers
network: true
overview: 'Califia Farms is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Consumer Packaged Goods, Plant-Based, and Beverages.


  Califia Farms'' developer surface includes support and 13 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.99
  coverage:
    artifact_dirs: 9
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
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 13.0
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
screenshot: https://apis.io/screenshots/califia-farms/califia-farms-2026-09-02T145008.png
security:
- kind: domain-security
  name: Califia Farms Domain Security
  slug: califia-farms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: califia-farms
tags:
- Company
- Food and Beverage
- Consumer Packaged Goods
- Plant-Based
- Beverages
- Retail
- Manufacturing
website: https://www.califiafarms.com/
---
