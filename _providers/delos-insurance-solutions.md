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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API documentation is gated behind Okta authentication, no accessible OpenAPI spec was found.
  name: Delos API
  slug: delos-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/delos-insurance-solutions/changelog/delos-insurance-solutions-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/delos-insurance-solutions-changelog.yml
- group: agent
  href: https://artifacts.apis.io/delos-insurance-solutions/well-known/delos-insurance-solutions-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/delos-insurance-solutions-well-known.yml
- group: other
  href: https://artifacts.apis.io/delos-insurance-solutions/hosts/delos-insurance-solutions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/delos-insurance-solutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/delos-insurance-solutions/vendors/delos-insurance-solutions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/delos-insurance-solutions-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getdelos.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getdelos.com/
- group: auth
  href: https://artifacts.apis.io/delos-insurance-solutions/security/delos-insurance-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/delos-insurance-solutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getdelos.com/
coverage:
  detail: Docs at https://docs.getdelos.com redirect to Okta login, blocking public access to API documentation.
  evidence:
  - status: 302
    url: https://docs.getdelos.com
  reason: auth-required
  state: gated
created: '2026-11-30'
description: Delos Insurance Solutions provides home insurance policies for California homeowners, using patented geospatial technology and wildfire science to assess risk. The company offers its products through agents and a direct portal, and its policies are issued by A‑rated carriers.
image: https://www.getdelos.com/og-default.png
layout: provider
modified: '2026-11-30'
name: Delos Insurance Solutions
nav: Providers
network: true
overview: 'Delos Insurance Solutions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Home Insurance, Wildfire Risk Modeling, Insurtech, California, and Agents.


  Delos Insurance Solutions'' developer surface includes changelog, documentation, and 6 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.65
      facet: regulatory
      mean: 16.6
      score: 12.3
      weight: 0.15
    base: 9.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.62
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 12.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Delos Insurance Solutions Domain Security
  slug: delos-insurance-solutions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: delos-insurance-solutions
tags:
- Home Insurance
- Wildfire Risk Modeling
- Insurtech
- California
- Agents
- Claims
website: https://www.getdelos.com/
---
