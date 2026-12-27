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
- description: Converge Insurance provides cyber insurance solutions; no public developer API is offered.
  name: Converge Insurance API
  slug: converge-insurance-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/converge-insurance/conformance/converge-insurance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/converge-insurance-conformance.yml
- group: other
  href: https://artifacts.apis.io/converge-insurance/hosts/converge-insurance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/converge-insurance-hosts.yml
- group: other
  href: https://artifacts.apis.io/converge-insurance/vendors/converge-insurance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/converge-insurance-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.convergeins.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.convergeins.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.convergeins.com/blog
- group: auth
  href: https://artifacts.apis.io/converge-insurance/security/converge-insurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/converge-insurance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.convergeins.com/
- group: commercial
  href: https://artifacts.apis.io/converge-insurance/terms/converge-insurance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/converge-insurance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/converge-insurance/privacy/converge-insurance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/converge-insurance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/converge-insurance/eligibility/converge-insurance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/converge-insurance-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/converge-insurance/data-license/converge-insurance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/converge-insurance-data-license.yml
coverage:
  checked: '2026-10-10'
  detail: Converge Insurance does not provide a public developer API; attempts to fetch OpenAPI specs returned 404.
  evidence:
  - status: 404
    url: https://api.convergeins.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-10-10'
description: Converge Insurance is a New York‑based cyber insurance MGA that combines advanced AI‑driven underwriting, a proprietary data ecosystem, and deep security expertise to deliver clear, confident cyber protection for businesses across the United States. The company’s platform fuses insurance expertise with technology to lower cyber risk and provide tailored coverage for mid‑size organizations.
image: https://www.convergeins.com/logo.png
layout: provider
modified: '2026-10-10'
name: Converge Insurance
nav: Providers
network: true
overview: 'Converge Insurance is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cyber Insurance, MGA, Artificial Intelligence, New York, and Technology.


  Converge Insurance''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 16.6
      score: 13.0
      weight: 0.15
    base: 14.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.77
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/converge-insurance/converge-insurance-2026-11-03T125230.png
security:
- kind: domain-security
  name: Converge Insurance Domain Security
  slug: converge-insurance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: converge-insurance
tags:
- Cyber Insurance
- MGA
- Artificial Intelligence
- New York
- Technology
website: https://www.convergeins.com/
---
