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
- group: other
  href: https://artifacts.apis.io/branch-energy/hosts/branch-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/branch-energy-hosts.yml
- group: other
  href: https://artifacts.apis.io/branch-energy/vendors/branch-energy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/branch-energy-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/branchenergy
- group: auth
  href: https://artifacts.apis.io/branch-energy/security/branch-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/branch-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://branchenergy.com
- group: docs
  title: ''
  type: Documentation
  url: https://branchenergy.com/about-us
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.branchenergy.com/
- group: operate
  title: ''
  type: Support
  url: https://branchenergy.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://branchenergy.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://branchenergy.com/terms
- group: commercial
  href: https://artifacts.apis.io/branch-energy/terms/branch-energy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/branch-energy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/branch-energy/privacy/branch-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/branch-energy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/branch-energy/eligibility/branch-energy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/branch-energy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/branch-energy/ai-preferences/branch-energy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/branch-energy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/branch-energy/data-license/branch-energy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/branch-energy-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://branchenergy.com
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-03'
description: Branch Energy is a Texas‑based retail electric provider offering commercial, industrial and residential electricity plans. It pairs electricity supply with behind‑the‑meter battery storage that the company owns, operates and insures, lowering costs and providing backup power during outages. The firm also offers fixed‑rate renewable electricity plans and aims to strengthen the Texas grid through distributed storage and demand‑response services.
layout: provider
modified: '2026-10-03'
name: Branch Energy
nav: Providers
network: true
overview: 'Branch Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Electricity, Battery Storage, Texas, and Retail.


  Branch Energy''s developer surface includes documentation, support, and 13 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 8.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.5
  coverage:
    artifact_dirs: 14
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/branch-energy/branch-energy-2026-11-03T122502.png
security:
- kind: domain-security
  name: Branch Energy Domain Security
  slug: branch-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: branch-energy
tags:
- Energy
- Electricity
- Battery Storage
- Texas
- Retail
website: https://branchenergy.com
---
