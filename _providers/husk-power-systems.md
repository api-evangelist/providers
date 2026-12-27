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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/husk-power-systems/security/husk-power-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/husk-power-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.huskpowersystems.com/
- group: company
  title: ''
  type: About
  url: https://www.huskpowersystems.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.huskpowersystems.com/News-and-Insights
- group: operate
  title: ''
  type: Support
  url: https://www.huskpowersystems.com/Contact-Us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.huskpowersystems.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.huskpowersystems.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HuskPowerSystems
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/husk-power-systems/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/huskpowersystem
- group: company
  title: ''
  type: Careers
  url: https://www.huskpowersystems.com/Careers
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.huskpowersystems.com/Investor-Relations
- group: other
  title: ''
  type: Listing
  url: https://forgeglobal.com/husk-power-systems_stock/
- group: agent
  href: https://artifacts.apis.io/husk-power-systems/llms/husk-power-systems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/husk-power-systems-llms.txt
- group: commercial
  href: https://artifacts.apis.io/husk-power-systems/terms/husk-power-systems-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/husk-power-systems-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/husk-power-systems/privacy/husk-power-systems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/husk-power-systems-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/husk-power-systems/data-license/husk-power-systems-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/husk-power-systems-data-license.yml
coverage:
  checked: '2026-08-22'
  detail: Husk ships software only as end-user and operator products (the HUSKify customer app and the Husk Neuron operations dashboard); the corporate site has no developer, API or docs section anywhere in its sitemap, and every contract-discovery path on huskpowersystems.com returns 404.
  evidence:
  - status: 404
    url: https://www.huskpowersystems.com/openapi.json
  - status: 404
    url: https://www.huskpowersystems.com/llms.txt
  - status: 404
    url: https://www.huskpowersystems.com/api-docs
  - status: 404
    url: https://www.huskpowersystems.com/.well-known/agent-card.json
  - status: 200
    url: https://www.huskpowersystems.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-08-22'
description: Husk Power Systems is an energy technology company, founded in 2008 and headquartered in Fort Collins, Colorado with operating hubs in Patna, Mumbai and Pune (India) and Abuja (Nigeria), that builds, owns and operates AI-enabled distributed renewable energy systems — community solar minigrids, commercial and industrial solar, and residential rooftop — for unserved and underserved communities, businesses and households across Africa and Asia. Husk operates one of the largest minigrid fleets in the world and pairs it with pay-as-you-go smart metering, a customer mobile app (HUSKify) and an internal operations platform (Husk Neuron). Its software is delivered as end-user and operator products; Husk publishes no public developer program, API documentation, SDKs or machine-readable API specifications.
image: https://framerusercontent.com/images/KsxpwZXwI91nHN7Wq2bl2MvoGeU.png
layout: provider
modified: '2026-08-22'
name: Husk Power Systems
nav: Providers
network: true
overview: 'Husk Power Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Renewable Energy, Solar, and Distributed Energy Resources.


  Husk Power Systems'' developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 13.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.34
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    - nigeria
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - india-south-asia
    - north-america
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/husk-power-systems/husk-power-systems-2026-09-02T145801.png
security:
- kind: domain-security
  name: Husk Power Systems Domain Security
  slug: husk-power-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: husk-power-systems
tags:
- Company
- Energy
- Renewable Energy
- Solar
- Distributed Energy Resources
- Minigrids
- Electrification
- Smart Metering
- Africa
- India
- Nigeria
- Climate Tech
website: https://www.huskpowersystems.com/
---
