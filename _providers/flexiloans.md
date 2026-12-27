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
- description: API documentation is provided via the support portal, but no machine‑readable contract (OpenAPI, GraphQL, etc.) was found.
  name: Flexiloans API
  slug: flexiloans-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/flexiloans/vendors/flexiloans-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flexiloans-vendors.yml
- group: agent
  href: https://artifacts.apis.io/flexiloans/llms/flexiloans-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flexiloans-llms.txt
- group: other
  href: https://artifacts.apis.io/flexiloans/hosts/flexiloans-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flexiloans-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flexiloans.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://help.flexiloans.com/support/home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flexiloans.com/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://flexiloans.com/loan/team
- group: company
  title: ''
  type: Blog
  url: https://flexiloans.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.flexiloans.com/
- group: auth
  href: https://artifacts.apis.io/flexiloans/security/flexiloans-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flexiloans-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flexiloans.com
coverage:
  checked: '2026-12-01'
  detail: Documentation pages are public but no OpenAPI/GraphQL/AsyncAPI spec could be retrieved.
  evidence:
  - status: 404
    url: https://help.flexiloans.com/openapi.json
  - status: 404
    url: https://api.flexiloans.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Flexiloans provides collateral‑free business loans to micro, small and medium enterprises (MSMEs) across India. Founded to address the financing gap for small businesses, FlexiLoans offers term loans, supply‑chain finance, and working‑capital solutions with quick digital approval, minimal documentation, and flexible repayment options. The platform serves over 100,000 businesses, emphasizing transparent interest rates, digital onboarding, and dedicated support for entrepreneurs.
image: https://flexiloans.com/images/logo.png
layout: provider
modified: '2026-12-01'
name: Flexiloans
nav: Providers
network: true
overview: 'Flexiloans is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Loans, MSME, and India.


  Flexiloans'' developer surface includes support, engineering blog, documentation, and 8 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.61
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flexiloans/flexiloans-2026-12-08T205903.png
security:
- kind: domain-security
  name: Flexiloans Domain Security
  slug: flexiloans-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flexiloans
tags:
- Company
- Finance
- Loans
- MSME
- India
website: https://flexiloans.com
---
