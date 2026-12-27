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
  href: https://artifacts.apis.io/codel-doors/hosts/codel-doors-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codel-doors-hosts.yml
- group: other
  href: https://artifacts.apis.io/codel-doors/vendors/codel-doors-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codel-doors-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.codeldoors.com/company/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.codeldoors.com/company/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.codeldoors.com/company/news/
- group: auth
  href: https://artifacts.apis.io/codel-doors/security/codel-doors-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codel-doors-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.codeldoors.com/
- group: commercial
  href: https://artifacts.apis.io/codel-doors/terms/codel-doors-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/codel-doors-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/codel-doors/privacy/codel-doors-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codel-doors-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/codel-doors/eligibility/codel-doors-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/codel-doors-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/codel-doors/ai-preferences/codel-doors-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/codel-doors-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/codel-doors/data-license/codel-doors-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/codel-doors-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.codeldoors.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-10-09'
description: Codel Doors manufactures and sells fiberglass and steel entry doors, patio doors, and interior doors. The company provides its products through a network of dealers and wholesale distributors. It offers collections such as Smooth Fiberglass, Oak Grain Textured Fiberglass, Contemporary Classics, Rustic, Steel, and Primed Shaker interior doors.
layout: provider
modified: '2026-10-09'
name: Codel Doors
nav: Providers
network: true
overview: Codel Doors is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Doors, Fiberglass Doors, Steel Doors, Patio Doors, and Interior Doors.
random_paper: 35
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.2
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 10.2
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
screenshot: https://apis.io/screenshots/codel-doors/codel-doors-2026-11-03T124723.png
security:
- kind: domain-security
  name: Codel Doors Domain Security
  slug: codel-doors-domain-security
  summary_line: TLSv1.3 · DMARC
slug: codel-doors
tags:
- Doors
- Fiberglass Doors
- Steel Doors
- Patio Doors
- Interior Doors
- Door Distribution
website: https://www.codeldoors.com/
---
