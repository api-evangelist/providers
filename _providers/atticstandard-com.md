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
- group: agent
  href: https://artifacts.apis.io/atticstandard-com/llms/atticstandard-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atticstandard-com-llms.txt
- group: other
  href: https://artifacts.apis.io/atticstandard-com/hosts/atticstandard-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atticstandard-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/atticstandard-com/vendors/atticstandard-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atticstandard-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.atticstandard.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AtticStandard
- group: auth
  href: https://artifacts.apis.io/atticstandard-com/security/atticstandard-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atticstandard-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atticstandard.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.atticstandard.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.atticstandard.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/atticstandard-com/terms/atticstandard-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atticstandard-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atticstandard-com/privacy/atticstandard-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atticstandard-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atticstandard-com/eligibility/atticstandard-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atticstandard-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/atticstandard-com/ai-preferences/atticstandard-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/atticstandard-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/atticstandard-com/data-license/atticstandard-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atticstandard-com-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: Attic Standard provides a price benchmark service but offers no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://www.atticstandard.com/
  reason: no-developer-program
  state: none
created: '2026-11-02'
description: Attic Standard provides the independent global price benchmark for AI inference. It aggregates published vendor rates, normalizes them into comparable units, and builds weekly indexes that buyers and sellers can use to price contracts, audit pricing fairness, and stabilize budgets. The service offers transparent methodology, data coverage across major AI inference providers, and a neutral reference point for procurement, finance, analysts, and investors.
image: https://cdn.prod.website-files.com/69908f8912eaccb119313c6e/6ab554cd9b77ea5bf8576c1e_b32ff927912fe6cbf27cf072f859e5cf_og-home.png
layout: provider
modified: '2026-11-02'
name: Attic Standard
nav: Providers
network: true
overview: Attic Standard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Inference, Benchmarks, Pricing, and Data.
random_paper: 26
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
    base: 14.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.92
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/atticstandard-com/atticstandard-com-2026-12-08T193224.png
security:
- kind: domain-security
  name: Attic Standard Domain Security
  slug: atticstandard-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atticstandard-com
tags:
- Artificial Intelligence
- Inference
- Benchmarks
- Pricing
- Data
website: https://atticstandard.com/
---
