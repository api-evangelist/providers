---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/gridium/plans/gridium-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gridium-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gridium/conformance/gridium-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gridium-conformance.yml
- group: other
  href: https://artifacts.apis.io/gridium/hosts/gridium-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gridium-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://gridium.com/sign-up/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gridium.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://gridium.com/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bklaas
- group: docs
  title: ''
  type: Documentation
  url: https://gridium.com/documentation/
- group: company
  title: ''
  type: Blog
  url: https://gridium.com/blog/
- group: auth
  href: https://artifacts.apis.io/gridium/security/gridium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gridium-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gridium.com/
coverage:
  checked: '2026-12-02'
  detail: Documentation is publicly accessible but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://gridium.com/documentation/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Gridium provides an Energy‑Management‑as‑a‑Service platform for commercial real‑estate owners and operators. Their solution turns building energy data into actionable insights, helping reduce energy costs by 5‑7% while lowering compliance risk. Gridium’s SaaS platform integrates utility data, machine‑learning analytics, and reporting tools to enable smarter energy decisions across portfolios. The company emphasizes sustainability, cost‑efficiency, and regulatory compliance for large‑scale property portfolios.
layout: provider
modified: '2026-12-02'
name: Gridium
nav: Providers
network: true
overview: 'Gridium is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy Management, Real Estate, Facilities, and Sustainability.


  Gridium''s developer surface includes signup flow, pricing, documentation, engineering blog, and 7 more developer resources.'
plans:
- name: Gridium Plans Pricing
  plan_count: 3
  slug: gridium-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 13.2
      score: 8.0
      weight: 0.15
    base: 19.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.56
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 12.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 35.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gridium/gridium-2026-12-08T213315.png
security:
- kind: domain-security
  name: Gridium Domain Security
  slug: gridium-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gridium
tags:
- Energy Management
- Real Estate
- Facilities
- Sustainability
website: https://gridium.com/
---
