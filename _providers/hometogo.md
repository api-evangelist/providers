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
  type: Website
  url: https://www.hometogo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.hometogo.com/partner/
- group: company
  title: ''
  type: Partner
  url: https://www.hometogo.com/doppelgaenger/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help-center.hometogo.com/
- group: operate
  title: ''
  type: Support
  url: https://help-center.hometogo.com/
- group: company
  title: ''
  type: Blog
  url: https://engineering.hometogo.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hometogo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hometogo.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hometogo.com/privacy-policy/
- group: commercial
  title: ''
  type: Legal
  url: https://www.hometogo.com/legal/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.hometogo.de/
- group: company
  title: ''
  type: About
  url: https://www.hometogo.com/about/
- group: company
  title: ''
  type: Press
  url: https://www.hometogo.com/news/
- group: agent
  href: https://artifacts.apis.io/hometogo/llms/hometogo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hometogo-llms.txt
- group: auth
  href: https://artifacts.apis.io/hometogo/security/hometogo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hometogo-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/hometogo/terms/hometogo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hometogo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hometogo/privacy/hometogo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hometogo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hometogo/eligibility/hometogo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hometogo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hometogo/ai-preferences/hometogo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hometogo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hometogo/data-license/hometogo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hometogo-data-license.yml
created: '2026-07-17'
description: HomeToGo is the world's largest marketplace and search engine for vacation rentals, aggregating roughly 20 million offers from thousands of providers worldwide across cabins, condos, houses, and apartments. Its B2B segment, HomeToGo_PRO, powers the supply side of travel with SaaS and tech-enabled services for individual hosts, property managers, and agencies. Through its Doppelgänger program HomeToGo offers partners multiple integration surfaces — API, White Label, Travel Agency Hub, ad placement, and pop-under — to embed its vacation-rental inventory. HomeToGo is a publicly listed company (Frankfurt Stock Exchange) and a portfolio company of Insight Partners. It does not publish a public, self-serve API specification; API access is arranged through its partner and supply programs.
image: https://cdn2.hometogo.net/assets/media/jpg/35674d7431489e6ae0e7361a9f0abcdc.jpg
layout: provider
modified: '2026-07-19'
name: HomeToGo
nav: Providers
network: true
overview: 'HomeToGo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Travel, Vacation Rentals, and Marketplace.


  HomeToGo''s developer surface includes support, engineering blog, legal docs, and 17 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.31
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
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 15.3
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
screenshot: https://apis.io/screenshots/hometogo/hometogo-2026-07-25T221344.png
security:
- kind: domain-security
  name: HomeToGo Domain Security
  slug: hometogo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hometogo
tags:
- Company
- Consumer
- Travel
- Vacation Rentals
- Marketplace
- Metasearch
- Hospitality
- Partner API
website: https://www.hometogo.com/
---
