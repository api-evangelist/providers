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
  href: https://artifacts.apis.io/slide-insurance/hosts/slide-insurance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/slide-insurance-hosts.yml
- group: other
  href: https://artifacts.apis.io/slide-insurance/vendors/slide-insurance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/slide-insurance-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.slideinsurance.com/help
- group: operate
  title: ''
  type: StatusPage
  url: https://status.slideinsurance.com/client-setup
- group: company
  title: ''
  type: Blog
  url: https://www.slideinsurance.com/blog/hip-vs-gable-roof
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/slideinsurance
- group: auth
  href: https://artifacts.apis.io/slide-insurance/security/slide-insurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slide-insurance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slideinsurance.com
coverage:
  checked: '2026-12-18'
  detail: No public API documentation or machine‑readable contract was found; attempts to fetch common OpenAPI files on the API host returned 404.
  evidence:
  - status: 404
    url: https://api.slideinsurance.com/openapi.json
  reason: tenant-only
  state: none
created: '2026-12-17'
description: Slide Insurance provides homeowners insurance tailored for modern renters and owners, offering fast online quotes, reliable coverage, and dedicated support. Their platform emphasizes a seamless digital experience, allowing customers to obtain quotes, manage policies, and file claims through an intuitive web interface. Founded to simplify insurance, Slide Insurance focuses on transparency, affordability, and responsive service.
layout: provider
modified: '2026-12-17'
name: Slide Insurance
nav: Providers
network: true
overview: 'Slide Insurance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Home Insurance, Condo Insurance, Landlord Insurance, Commercial Property Insurance, and Surplus-lines.


  Slide Insurance''s developer surface includes support, engineering blog, and 6 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 8.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.29
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Slide Insurance Domain Security
  slug: slide-insurance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: slide-insurance
tags:
- Home Insurance
- Condo Insurance
- Landlord Insurance
- Commercial Property Insurance
- Surplus-lines
- Independent Agents
- Florida
- California
website: https://slideinsurance.com
---
