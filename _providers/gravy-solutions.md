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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Gravy Solutions offers API-driven services for payment recovery and revenue optimization.
  name: Gravy Solutions API
  slug: gravy-solutions-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/gravy-solutions/vendors/gravy-solutions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gravy-solutions-vendors.yml
- group: other
  href: https://artifacts.apis.io/gravy-solutions/hosts/gravy-solutions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gravy-solutions-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
- group: auth
  href: https://artifacts.apis.io/gravy-solutions/security/gravy-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gravy-solutions-domain-security.yml
coverage:
  checked: '2026-12-03'
  detail: The provider's website is a JavaScript shell with no machine‑readable API spec discovered.
  evidence:
  - status: 200
    url: https://www.gravysolutions.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Gravy Solutions provides a suite of API-driven services aimed at simplifying data integration and workflow automation for businesses. The company focuses on delivering robust, secure, and scalable solutions that enable clients to connect disparate systems, automate routine tasks, and gain actionable insights through unified data pipelines. Their offerings include API management tools, data transformation services, and consulting to help organizations accelerate digital transformation initiatives.
layout: provider
modified: '2026-12-02'
name: Gravy Solutions
nav: Providers
network: true
overview: Gravy Solutions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Integration, Automation, Data, and Workflows.
random_paper: 10
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.1
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 3.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gravy-solutions/gravy-solutions-2026-12-08T213154.png
security:
- kind: domain-security
  name: Gravy Solutions Domain Security
  slug: gravy-solutions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gravy-solutions
tags:
- Company
- Integration
- Automation
- Data
- Workflows
website: https://www.nasdaqprivatemarket.com/
---
