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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/sylvatex/llms/sylvatex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sylvatex-llms.txt
- group: other
  href: https://artifacts.apis.io/sylvatex/hosts/sylvatex-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sylvatex-hosts.yml
- group: other
  href: https://artifacts.apis.io/sylvatex/vendors/sylvatex-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sylvatex-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sylvatex/security/sylvatex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sylvatex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sylvatex.com
- group: company
  title: ''
  type: Newsroom
  url: https://sylvatex.com/newsroom/
- group: operate
  title: ''
  type: Contact
  url: https://sylvatex.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://sylvatex.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sylvatex/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sylvatex.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sylvatex.com/privacy/
coverage:
  checked: '2026-12-24'
  detail: Sylvatex is a cathode-active-material manufacturer whose WordPress site (sylvatex.com) links no developer, docs or API pages, and no OpenAPI, Swagger, GraphQL or WSDL contract answers on its host.
  evidence:
  - status: 200
    url: https://sylvatex.com
  - status: 404
    url: https://sylvatex.com/openapi.json
  - status: 404
    url: https://sylvatex.com/swagger.json
  - status: 404
    url: https://sylvatex.com/graphql
  reason: not-a-software-company
  state: none
created: '2026-12-18'
description: Sylvatex (SVX) is a battery materials company developing a precursor-free manufacturing platform for cathode active material (CAM). Its process uses no additional water, domestic inputs and proven equipment to cut cost, capital and carbon in cathode production for EV, grid storage and defense supply chains, and is positioned as FEOC-compliant to strengthen Western battery supply chains. No public API is published.
image: https://sylvatex.com/wp-content/uploads/2026/09/SVX.jpg
layout: provider
modified: '2026-12-24'
name: Sylvatex
nav: Providers
network: true
overview: Sylvatex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Battery Materials, Cathode Active Materials, Energy Storage, and Electric Vehicles.
plans:
- name: Sylvatex Plans Pricing
  plan_count: 0
  slug: sylvatex-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Sylvatex Rate Limits
  slug: sylvatex-rate-limits
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.5
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.8
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sylvatex Domain Security
  slug: sylvatex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sylvatex
tags:
- Company
- Battery Materials
- Cathode Active Materials
- Energy Storage
- Electric Vehicles
- Manufacturing
- Clean Energy
website: https://sylvatex.com
---
