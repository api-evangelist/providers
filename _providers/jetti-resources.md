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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/jetti-resources/security/jetti-resources-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jetti-resources-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/jetti-resources/llms/jetti-resources-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jetti-resources-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.jettiresources.com/
- group: company
  title: ''
  type: About
  url: https://www.jettiresources.com/about-jetti
- group: other
  title: ''
  type: Technology
  url: https://www.jettiresources.com/our-technology
- group: company
  title: ''
  type: News
  url: https://www.jettiresources.com/news-and-reports/press-releases
- group: other
  title: ''
  type: Reports
  url: https://www.jettiresources.com/news-and-reports/reports
- group: other
  title: ''
  type: Sustainability
  url: https://www.jettiresources.com/sustainability
- group: operate
  title: ''
  type: Support
  url: https://www.jettiresources.com/contact-us
- group: company
  title: ''
  type: Careers
  url: https://www.jettiresources.com/careers
- group: start
  title: ''
  type: CustomerPortal
  url: https://www.jettiresources.com/customer-portal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jettiresources.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jettiresources.com/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.jettiresources.com/cookie-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jetti-resources/
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/jetti-resources_stock/
- group: commercial
  href: https://artifacts.apis.io/jetti-resources/terms/jetti-resources-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jetti-resources-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jetti-resources/privacy/jetti-resources-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jetti-resources-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jetti-resources/eligibility/jetti-resources-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jetti-resources-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jetti-resources/ai-preferences/jetti-resources-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jetti-resources-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jetti-resources/data-license/jetti-resources-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jetti-resources-data-license.yml
coverage:
  checked: '2026-08-23'
  detail: Jetti Resources licenses a copper-leaching catalyst and modular dosing plants to mine operators — the product is chemistry and metallurgy, not software — and its only authenticated surface is an Intralinks-hosted document room for existing licensees, reached by contacting a Jetti account manager rather than by signing up; every spec, llms.txt and .well-known discovery path on www.jettiresources.com returns a genuine Next.js 404, confirmed against an invalid control path.
  evidence:
  - status: 404
    url: https://www.jettiresources.com/openapi.json
  - status: 404
    url: https://www.jettiresources.com/.well-known/api-catalog
  - status: 404
    url: https://www.jettiresources.com/.well-known/agent-card.json
  - status: 404
    url: https://www.jettiresources.com/llms.txt
  - status: 404
    url: https://www.jettiresources.com/control-path-does-not-exist-9f3a2b
  - status: 200
    url: https://www.jettiresources.com/customer-portal
  - status: 200
    url: https://api.github.com/orgs/jetti-resources
  reason: not-a-software-company
  state: none
created: '2026-08-23'
description: 'Jetti Resources is a Boulder, Colorado based metallurgical technology company whose catalytic leaching process unlocks copper from low-grade primary sulfide ores such as chalcopyrite — roughly 70% of the world''s copper resources — that conventional pyrometallurgy cannot treat economically and that bioleaching cannot treat at all because of the passivation layer that halts extraction. Jetti''s catalyst prevents that layer from forming, allowing uninterrupted heap and stockpile leaching through existing bioleach and SX-EW circuits using modular, standardized micro plants that require no additional permits. The technology has been deployed commercially since 2019, including at Capstone''s Pinto Valley mine in Arizona and Freeport-McMoRan''s El Abra operation in Chile, and the company is backed by BHP, Freeport-McMoRan, Mitsubishi Corporation, BMW Group, BlackRock, T. Rowe Price, Orion Resource Partners, DNS Capital and Zoma Capital. Jetti sells a chemical and process technology
  licence to mine operators rather than software: it runs no developer program, publishes no public API, SDK or machine-readable specification, and its only authenticated surface is an Intralinks-hosted customer portal for existing licensees.'
image: https://www.jettiresources.com/opengraph-image
layout: provider
modified: '2026-08-23'
name: Jetti Resources
nav: Providers
network: true
overview: 'Jetti Resources is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mining, Copper, Critical Minerals, and Metals.


  Jetti Resources'' developer surface includes product news, support, and 19 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 13.2
      score: 7.2
      weight: 0.15
    base: 12.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.42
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
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jetti-resources/jetti-resources-2026-10-11T105926.png
security:
- kind: domain-security
  name: Jetti Resources Domain Security
  slug: jetti-resources-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jetti-resources
tags:
- Company
- Mining
- Copper
- Critical Minerals
- Metals
- Hydrometallurgy
- Cleantech
- Energy Transition
- Sustainability
- Industrial Technology
website: https://www.jettiresources.com/
---
