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
  href: https://artifacts.apis.io/climeworks/security/climeworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/climeworks-domain-security.yml
- group: build
  href: https://artifacts.apis.io/climeworks/packages/climeworks-packages.yml
  title: ''
  type: Packages
  url: packages/climeworks-packages.yml
- group: design
  href: https://artifacts.apis.io/climeworks/conformance/climeworks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/climeworks-conformance.yml
- group: agent
  href: https://artifacts.apis.io/climeworks/llms/climeworks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/climeworks-llms.txt
- group: company
  title: ''
  type: Website
  url: https://climeworks.com/
- group: operate
  title: ''
  type: Support
  url: https://climeworks.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://climeworks.com/faqs
- group: company
  title: ''
  type: Blog
  url: https://climeworks.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/climeworks
- group: commercial
  title: ''
  type: Pricing
  url: https://climeworks.com/actnow
- group: start
  title: ''
  type: Login
  url: https://platform.climeworks.com/s/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://climeworks.com/website-terms-use
- group: commercial
  title: ''
  type: TermsAndConditions
  url: https://climeworks.com/general-terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://climeworks.com/website-privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://climeworks.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/climeworks
- group: company
  title: ''
  type: Twitter
  url: https://x.com/climeworks
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Climeworks
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/climeworks_stock/
- group: commercial
  href: https://artifacts.apis.io/climeworks/terms/climeworks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/climeworks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/climeworks/privacy/climeworks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/climeworks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/climeworks/eligibility/climeworks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/climeworks-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/climeworks/ai-preferences/climeworks-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/climeworks-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/climeworks/data-license/climeworks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/climeworks-data-license.yml
created: '2026-08-01'
description: 'Climeworks AG is a Swiss carbon dioxide removal company founded in 2009 as an ETH Zurich spin-off by Christoph Gebald and Jan Wurzbacher. It designs, builds and operates direct air capture (DAC) plants that filter CO2 out of ambient air through an adsorption-desorption cycle and then permanently mineralize it underground with storage partners such as Carbfix in Iceland - the Orca and Mammoth facilities. Through Climeworks Solutions it also sells risk-mitigated carbon removal portfolios that blend its own DAC removals with certified third-party suppliers, delivered within seven years of purchase and tracked by corporate buyers in an online customer platform. Climeworks is a supplier of carbon removal rather than a software vendor: it publishes no public developer portal, no API documentation and no machine-readable API contract, and its removals reach programmatic buyers through third-party carbon marketplaces instead.'
image: https://avatars.githubusercontent.com/u/61453651?v=4
layout: provider
modified: '2026-08-01'
name: Climeworks
nav: Providers
network: true
overview: 'Climeworks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Carbon Removal, Direct Air Capture, Climate Tech, and Sustainability.


  Climeworks'' developer surface includes support, engineering blog, pricing, and 21 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 13.2
      score: 13.0
      weight: 0.15
    base: 19.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.48
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 19.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/climeworks/climeworks-2026-08-07T163453.png
security:
- kind: domain-security
  name: Climeworks Domain Security
  slug: climeworks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: climeworks
tags:
- Company
- Carbon Removal
- Direct Air Capture
- Climate Tech
- Sustainability
- Energy
- Switzerland
- Climate
website: https://climeworks.com/
---
