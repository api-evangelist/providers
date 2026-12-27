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
- description: API for Highway Benefits platform offering employee benefit solutions.
  name: Highway Benefits API
  slug: highway-benefits-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/highway-benefits/conformance/highway-benefits-conformance.yml
  title: ''
  type: Conformance
  url: conformance/highway-benefits-conformance.yml
- group: other
  href: https://artifacts.apis.io/highway-benefits/hosts/highway-benefits-hosts.yml
  title: ''
  type: Hosts
  url: hosts/highway-benefits-hosts.yml
- group: other
  href: https://artifacts.apis.io/highway-benefits/vendors/highway-benefits-vendors.yml
  title: ''
  type: Vendors
  url: vendors/highway-benefits-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.vanta.com?customerbadge
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.highwaybenefits.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.highwaybenefits.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.highwaybenefits.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.highwaybenefits.com/blog
- group: auth
  href: https://artifacts.apis.io/highway-benefits/security/highway-benefits-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/highway-benefits-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.highwaybenefits.com/
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on any discovered host.
  evidence:
  - status: 0
    url: https://api.highwaybenefits.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Highway Benefits provides tax‑free employee benefit solutions, enabling companies to offer student‑loan repayment, tuition reimbursement, and other education‑related financial assistance. The platform simplifies administration and helps improve employee financial well‑being while delivering tax advantages for both employers and staff.
image: https://cdn.prod.website-files.com/620584c56a6573e332a4c9aa/660339ad64865043335747dd_Default%20Open%20Graph%20Image.png
layout: provider
modified: '2026-12-03'
name: Highway Benefits
nav: Providers
network: true
overview: 'Highway Benefits is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Benefits, Employee, Finance, Education, and Tax.


  Highway Benefits'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 18.4
      score: 21.1
      weight: 0.15
    base: 13.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.62
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.6
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/highway-benefits/highway-benefits-2026-12-08T214638.png
security:
- kind: domain-security
  name: Highway Benefits Domain Security
  slug: highway-benefits-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: highway-benefits
tags:
- Benefits
- Employee
- Finance
- Education
- Tax
website: https://www.highwaybenefits.com/
---
