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
  href: https://artifacts.apis.io/compumatrix/hosts/compumatrix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/compumatrix-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://www.compumatrix.com/sign-in/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/compumatrix
- group: auth
  href: https://artifacts.apis.io/compumatrix/security/compumatrix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compumatrix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.compumatrix.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.compumatrix.com/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.compumatrix.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.compumatrix.com/privacy
- group: commercial
  href: https://artifacts.apis.io/compumatrix/terms/compumatrix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/compumatrix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/compumatrix/privacy/compumatrix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/compumatrix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/compumatrix/eligibility/compumatrix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/compumatrix-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/compumatrix/data-license/compumatrix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/compumatrix-data-license.yml
coverage:
  checked: '2026-10-10'
  detail: The provider's site returns HTML for typical OpenAPI URLs, offering no machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.compumatrix.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-10'
description: Compumatrix is a global web technologies and financial technology company founded in November 2006, based in Las Vegas, Nevada. It offers a social networking platform with a revenue sharing program, virtual prepaid cards, and a decentralized exchange. The company provides web development, mobile apps, CRM, ERP, and digital marketing services, aiming to empower entrepreneurs and individuals to earn online income through its platform.
layout: provider
modified: '2026-10-10'
name: Compumatrix
nav: Providers
network: true
overview: 'Compumatrix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web Technology, Fintech, Social Network, and Entrepreneurship.


  Compumatrix''s developer surface includes documentation and 11 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 13.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.01
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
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
  previous_composite: 12.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/compumatrix/compumatrix-2026-11-03T125023.png
security:
- kind: domain-security
  name: Compumatrix Domain Security
  slug: compumatrix-domain-security
  summary_line: TLSv1.3
slug: compumatrix
tags:
- Company
- Web Technology
- Fintech
- Social Network
- Entrepreneurship
website: https://www.compumatrix.com
---
