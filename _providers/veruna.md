---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
api_count: 1
apis:
- description: Amplo (formerly Veruna) states that the same API that powers Amplo AMS is available to agencies with their own tools and development teams, so they can keep Amplo as the system of record while working
  name: Amplo API
  slug: amplo-api
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/veruna/integrations/veruna-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/veruna-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/veruna/changelog/veruna-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/veruna-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.salesforce.com/products/all/maintenances
- group: design
  href: https://artifacts.apis.io/veruna/lifecycle/veruna-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/veruna-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/veruna/conformance/veruna-conformance.yml
  title: ''
  type: Conformance
  url: conformance/veruna-conformance.yml
- group: other
  href: https://artifacts.apis.io/veruna/hosts/veruna-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/veruna-hosts.yml
- group: other
  href: https://artifacts.apis.io/veruna/vendors/veruna-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/veruna-vendors.yml
- group: auth
  href: https://artifacts.apis.io/veruna/security/veruna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veruna-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/veruna
created: '2026-12-24'
description: Veruna is an insurtech company founded in 2015 and based in Hopkinton, Massachusetts, that builds an insurance agency management system (AMS) for independent property and casualty agencies, built on the Salesforce platform. It is listed on the EquityZen secondary market. Third-party coverage reports that Veruna rebranded as amplo in September 2025, and veruna.com now redirects to amplo.com; that rebrand has not yet been adopted on this record.
layout: provider
modified: '2026-12-24'
name: Veruna
nav: Providers
network: true
overview: 'Veruna is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Agency Management, and Salesforce.


  Veruna''s developer surface includes changelog and 8 more developer resources.'
plans:
- name: Veruna Plans Pricing
  plan_count: 0
  slug: veruna-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Veruna Rate Limits
  slug: veruna-rate-limits
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 16.6
      score: 6.2
      weight: 0.15
    base: 11.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.32
  coverage:
    artifact_dirs: 13
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 53.6
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Veruna Domain Security
  slug: veruna-domain-security
  summary_line: TLSv1.3 · DMARC
slug: veruna
tags:
- Company
- Insurance
- Insurtech
- Agency Management
- Salesforce
- Software-as-a-Service
website: https://equityzen.com/company/veruna
---
