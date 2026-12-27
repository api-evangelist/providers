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
  href: https://artifacts.apis.io/pacificorp-com/hosts/pacificorp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pacificorp-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pacificorp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pacificorp.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.pacificorp.com/about/newsroom/news-releases.html
- group: auth
  href: https://artifacts.apis.io/pacificorp-com/security/pacificorp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pacificorp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pacificorp.com
- group: company
  title: ''
  type: Website
  url: https://www.pacificpower.net
- group: company
  title: ''
  type: Website
  url: https://www.rockymountainpower.net
- group: commercial
  href: https://artifacts.apis.io/pacificorp-com/terms/pacificorp-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pacificorp-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pacificorp-com/privacy/pacificorp-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pacificorp-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pacificorp-com/eligibility/pacificorp-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pacificorp-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/pacificorp-com/data-license/pacificorp-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pacificorp-com-data-license.yml
coverage:
  detail: PacifiCorp publishes no developer program or API. Pre-flight contract discovery on www.pacificorp.com, careers.pacificorp.com and api.pacificorp.com found no OpenAPI, AsyncAPI, GraphQL or MCP; api.pacificorp.com and developer.pacificorp.com do not resolve; www.pacificorp.com/greenbutton 404s, and no Green Button Connect offering was found on pacificpower.net (the energy-usage page is account-portal only). Transmission data flows through an OATI-hosted OASIS under the OATT, which was unreachable from the probe and is not a developer API.
  evidence:
  - status: unresolved
    url: https://api.pacificorp.com
  - status: unresolved
    url: https://developer.pacificorp.com
  - status: 404
    url: https://www.pacificorp.com/greenbutton
  - status: 200
    url: https://www.pacificpower.net/my-account/energy-usage.html
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: PacifiCorp, a Berkshire Hathaway Energy subsidiary headquartered in Portland, Oregon, is an electric utility serving customers in six western states as Pacific Power (Oregon, Washington, California) and Rocky Mountain Power (Utah, Wyoming, Idaho), and operates the PACE and PACW balancing authority areas. It publishes no public developer API.
layout: provider
modified: '2026-10-13'
name: PacifiCorp
nav: Providers
network: true
overview: PacifiCorp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Electric Utility, and Utilities.
random_paper: 20
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 13.2
      score: 10.0
      weight: 0.15
    base: 9.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.23
  coverage:
    artifact_dirs: 10
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 37.5
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pacificorp-com/pacificorp-com-2026-11-03T140845.png
security:
- kind: domain-security
  name: PacifiCorp Domain Security
  slug: pacificorp-com-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: pacificorp-com
tags:
- Company
- Energy
- Electric Utility
- Utilities
website: https://www.pacificorp.com
---
