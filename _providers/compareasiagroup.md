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
api_count: 1
apis:
- description: MoneyHero Group provides personal finance comparison services across Asia. No public machine‑readable API contract was found.
  name: MoneyHero Group API
  slug: moneyhero-group-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/compareasiagroup/hosts/compareasiagroup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/compareasiagroup-hosts.yml
- group: other
  href: https://artifacts.apis.io/compareasiagroup/vendors/compareasiagroup-vendors.yml
  title: ''
  type: Vendors
  url: vendors/compareasiagroup-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.moneyherogroup.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moneyherogroup.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.moneyherogroup.com/news
- group: auth
  href: https://artifacts.apis.io/compareasiagroup/security/compareasiagroup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compareasiagroup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.moneyherogroup.com
- group: commercial
  href: https://artifacts.apis.io/compareasiagroup/terms/compareasiagroup-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/compareasiagroup-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/compareasiagroup/eligibility/compareasiagroup-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/compareasiagroup-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/compareasiagroup/ai-preferences/compareasiagroup-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/compareasiagroup-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/compareasiagroup/data-license/compareasiagroup-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/compareasiagroup-data-license.yml
coverage:
  checked: '2026-10-10'
  detail: No OpenAPI, AsyncAPI, GraphQL or other contract was discoverable on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.moneyherogroup.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-09'
description: CompareAsiaGroup, now operating as MoneyHero Group, is an Asia‑focused personal finance comparison platform offering users the ability to compare credit cards, loans, insurance and savings products across Hong Kong, Singapore, Taiwan and the Philippines. The company runs multiple brands and serves millions of users, providing tools, content and partnerships to help consumers make informed financial decisions.
image: https://cdn.prod.website-files.com/67b30b2f7c5eddbab58f0cd9/67ceb3e993f83298663e4fec_mhg-cover-image.jpg
layout: provider
modified: '2026-10-09'
name: Compareasiagroup
nav: Providers
network: true
overview: Compareasiagroup is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Comparison, Asia, and Fintech.
random_paper: 34
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.61
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 10.6
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/compareasiagroup/compareasiagroup-2026-11-03T125000.png
security:
- kind: domain-security
  name: Compareasiagroup Domain Security
  slug: compareasiagroup-domain-security
  summary_line: TLSv1.3 · DMARC
slug: compareasiagroup
tags:
- Company
- Finance
- Comparison
- Asia
- Fintech
website: https://www.moneyherogroup.com
---
