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
  href: https://artifacts.apis.io/eat-just/security/eat-just-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eat-just-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ju.st/
- group: company
  title: ''
  type: About
  url: https://www.ju.st/about
- group: operate
  title: ''
  type: Contact
  url: https://www.ju.st/contact-us
- group: operate
  title: ''
  type: Support
  url: https://www.ju.st/faq
- group: company
  title: ''
  type: Blog
  url: https://www.ju.st/stories
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ju.st/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ju.st/terms
- group: company
  title: ''
  type: Careers
  url: https://www.ju.st/careers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EatJust
- group: other
  title: ''
  type: Investment
  url: https://www.hiive.com/securities/eat-just-stock
- group: agent
  href: https://artifacts.apis.io/eat-just/llms/eat-just-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eat-just-llms.txt
- group: commercial
  href: https://artifacts.apis.io/eat-just/terms/eat-just-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eat-just-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eat-just/privacy/eat-just-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eat-just-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eat-just/eligibility/eat-just-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eat-just-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eat-just/ai-preferences/eat-just-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eat-just-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eat-just/data-license/eat-just-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eat-just-data-license.yml
created: '2026-08-04'
description: Eat Just, Inc. is a food technology company founded in 2011 by Josh Tetrick and Josh Balk, headquartered in Alameda, California, that makes plant-based alternatives to animal products. Its flagship product is JUST Egg, a liquid and folded plant-based egg made from mung bean protein, alongside JUST Meat, JUST Protein and JUST condiments. Its GOOD Meat subsidiary produces cultivated chicken and in December 2020 became the first company in the world to receive regulatory approval to sell cultivated meat, in Singapore, followed by US FDA and USDA approval in June 2023. The company sells through retail, foodservice, restaurant and industrial channels in North America and Europe. Eat Just publishes no public developer portal, API documentation or machine-readable API contract; this profile records its public web and corporate surface only.
image: https://ricjgeipfnnvkohg.public.blob.vercel-storage.com/images/storyblok/466c6233d7-eat-just_meta.jpg
layout: provider
modified: '2026-08-04'
name: Eat Just
nav: Providers
network: true
overview: 'Eat Just is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Food and Beverage, Consumer Packaged Goods, and Plant-Based.


  Eat Just''s developer surface includes support, engineering blog, and 15 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.56
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.6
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
screenshot: https://apis.io/screenshots/eat-just/eat-just-2026-08-07T164651.png
security:
- kind: domain-security
  name: Eat Just Domain Security
  slug: eat-just-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eat-just
tags:
- Company
- Food
- Food and Beverage
- Consumer Packaged Goods
- Plant-Based
- Alternative Protein
- Cultivated Meat
- Food Technology
- Agriculture
- Manufacturing
website: https://www.ju.st/
---
