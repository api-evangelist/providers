---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/clean-energy-fuels/plans/clean-energy-fuels-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clean-energy-fuels-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/clean-energy-fuels/rate-limits/clean-energy-fuels-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clean-energy-fuels-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clean-energy-fuels/finops/clean-energy-fuels-finops.yml
  title: ''
  type: FinOps
  url: finops/clean-energy-fuels-finops.yml
- group: auth
  href: https://artifacts.apis.io/clean-energy-fuels/security/clean-energy-fuels-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clean-energy-fuels-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clean-energy-fuels-corp
- group: company
  title: ''
  type: Blog
  url: https://cleanenergyfuels.com/feed
- group: company
  title: ''
  type: Website
  url: https://cleanenergyfuels.com
- group: agent
  href: https://artifacts.apis.io/clean-energy-fuels/llms/clean-energy-fuels-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clean-energy-fuels-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://cleanenergyfuels.com/customer-service
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cleanenergyfuels.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cleanenergyfuels.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://cleanenergyfuels.com/about-us/newsroom
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.cleanenergyfuels.com/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ce_renewables
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/CENatGas
- group: commercial
  href: https://artifacts.apis.io/clean-energy-fuels/terms/clean-energy-fuels-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clean-energy-fuels-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clean-energy-fuels/eligibility/clean-energy-fuels-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clean-energy-fuels-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clean-energy-fuels/ai-preferences/clean-energy-fuels-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clean-energy-fuels-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clean-energy-fuels/data-license/clean-energy-fuels-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clean-energy-fuels-data-license.yml
coverage:
  checked: '2026-09-17'
  detail: Clean Energy Fuels is a renewable-natural-gas producer and fueling-station operator whose public surface is a WordPress marketing site, a Q4 investor site and a React station locator; the api.cleanenergyfuels.com and developer.cleanenergyfuels.com hosts the prior scaffolded record named do not resolve in DNS (NXDOMAIN), every /openapi.json, /graphql, /.well-known/* and agent-card path on cleanenergyfuels.com, www and investors 404s (negative control 404s too), stations.cleanenergyfuels.com answers 500 for every non-root path, no GitHub org or npm/PyPI package exists, and the station locator reads its data from a static allstations.json in a contractor's (KMicro-Tech) GitHub repo rather than a company-served API. The customer fuel-card portal named in llms.txt has no public link or docs.
  evidence:
  - note: NXDOMAIN
    status: 0
    url: https://api.cleanenergyfuels.com/
  - note: NXDOMAIN
    status: 0
    url: https://developer.cleanenergyfuels.com/docs
  - status: 404
    url: https://cleanenergyfuels.com/openapi.json
  - status: 404
    url: https://cleanenergyfuels.com/.well-known/agent-card.json
  - status: 404
    url: https://cleanenergyfuels.com/.well-known/clean-energy-fuels-negative-control-9c1f2a7e.json
  - status: 500
    url: https://stations.cleanenergyfuels.com/openapi.json
  - status: 200
    url: https://cleanenergyfuels.com/llms.txt
  - status: 404
    url: https://api.github.com/orgs/cleanenergyfuels
  reason: not-a-software-company
  state: none
created: '2026-04-19'
description: 'Clean Energy Fuels Corp. (Nasdaq: CLNE) is North America''s largest provider of renewable natural gas (RNG) for the transportation industry. It produces RNG at dairy-farm and landfill facilities and delivers it as CNG or LNG through a network of more than 600 fueling stations across the United States and Canada, alongside hydrogen fueling, bulk LNG and turnkey fleet services. The company publishes no developer program, public API, SDK or machine-readable contract; its only machine-readable surface is an llms.txt at the apex domain and a React station locator that reads static JSON from a contractor''s GitHub repository.'
finops:
- has_sources: true
  method: generated
  name: Clean Energy Fuels Finops
  primary_unit: ''
  service_category: Energy / Fueling
  slug: clean-energy-fuels-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clean-energy-fuels.png
layout: provider
modified: '2026-09-17'
name: Clean Energy Fuels
nav: Providers
network: true
overview: 'Clean Energy Fuels is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Natural Gas, Renewables, Transportation, Renewable Natural Gas, and Hydrogen.


  Clean Energy Fuels'' developer surface includes engineering blog, support, YouTube channel, and 16 more developer resources.'
plans:
- name: Clean Energy Fuels Plans Pricing
  plan_count: 1
  slug: clean-energy-fuels-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: Clean Energy Fuels Rate Limits
  slug: clean-energy-fuels-rate-limits
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 14.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.5
  coverage:
    artifact_dirs: 14
    catalog_earned: 31.0
    catalog_earned_first_party: 0.0
    catalog_gap: 84.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clean-energy-fuels/clean-energy-fuels-2026-06-20T174450.png
security:
- kind: domain-security
  name: Clean Energy Fuels Domain Security
  slug: clean-energy-fuels-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clean-energy-fuels
tags:
- Natural Gas
- Renewables
- Transportation
- Renewable Natural Gas
- Hydrogen
- Fleet Fueling
- LNG
- Energy
website: https://cleanenergyfuels.com
---
