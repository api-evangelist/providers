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
- description: Microvast provides industrial lithium‑ion battery solutions and offers a developer portal at dev.microvast.com.
  name: Microvast API
  slug: microvast-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/microvast/vendors/microvast-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microvast-vendors.yml
- group: other
  href: https://artifacts.apis.io/microvast/hosts/microvast-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microvast-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://microvast.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://microvast.com/contact/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://microvast.com/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://microvast.com/company/leadership
- group: docs
  title: ''
  type: Documentation
  url: https://dev.microvast.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Microvast
- group: auth
  href: https://artifacts.apis.io/microvast/security/microvast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microvast-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://microvast.com
coverage:
  checked: '2026-12-14'
  detail: Developer portal provides documentation but no public OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is available.
  evidence:
  - status: 200
    url: https://dev.microvast.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Microvast provides industrial lithium‑ion battery solutions, delivering high energy density, fast charging, long cycle life, and built‑in safety. Their technology boosts efficiency, lowers costs, and accelerates clean‑energy adoption and electrification across sectors such as automotive, energy storage, and aerospace. The company emphasizes advanced battery design, sustainability, and innovative power‑management systems to meet growing demand for reliable, high‑performance energy storage.
layout: provider
modified: '2026-12-14'
name: Microvast
nav: Providers
network: true
overview: 'Microvast is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Battery, Energy Storage, Clean Energy, and Automotive.


  Microvast''s developer surface includes support, documentation, and 8 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 13.2
      score: 9.8
      weight: 0.15
    base: 12.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.85
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Microvast Domain Security
  slug: microvast-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: microvast
tags:
- Company
- Battery
- Energy Storage
- Clean Energy
- Automotive
website: https://microvast.com
---
