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
  href: https://artifacts.apis.io/vector-flow/hosts/vector-flow-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vector-flow-hosts.yml
- group: build
  href: https://artifacts.apis.io/vector-flow/integrations/vector-flow-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vector-flow-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vector-flow/vendors/vector-flow-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vector-flow-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vector-flow/security/vector-flow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vector-flow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/company/vector-flow/
coverage:
  checked: '2026-12-24'
  detail: Vector Flow's own domain vectorflow.com (and www.) serves only a "Site Discontinued" holding page and returns 404 for /docs, /api-docs, /openapi.json and /swagger.json, so there is no developer portal or contract left to read; the only public integration detail sits on partner pages (the LenelS2 OAAP Vector Flow Connector for OnGuard, Nedap AEOS), not on Vector Flow hosts. getvectorflow.com, vectorflow.io and vector-flow.com belong to unrelated businesses and were not adopted.
  evidence:
  - status: 200
    url: https://vectorflow.com/
  - status: 200
    url: https://www.vectorflow.com/
  - status: 404
    url: https://vectorflow.com/docs
  - status: 404
    url: https://vectorflow.com/openapi.json
  reason: defunct
  state: none
created: '2026-12-24'
description: Vector Flow, Inc. is a privately held physical security technology company headquartered in Saratoga, California, founded in 2019 and led by founder, CEO and president Ajay Jain. It launched in March 2021 with an AI-driven, data-centric physical security automation platform, combining an application design studio, a workbench, an integrated data lake and a machine-learning framework, aimed at physical identity and access management (PIAM), visitor management, security operations center (SOC) automation and cyber-physical defense. Its shares are listed on the Nasdaq Private Market secondary venue. The company domain vectorflow.com currently serves only a "Site Discontinued" maintenance page, and no public API, developer portal or documentation was found.
layout: provider
modified: '2026-12-24'
name: Vector Flow
nav: Providers
network: true
overview: Vector Flow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Physical Security, Identity and Access Management, Identity, and Security Automation.
random_paper: 24
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.66
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vector Flow Domain Security
  slug: vector-flow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vector-flow
tags:
- Company
- Physical Security
- Identity and Access Management
- Identity
- Security Automation
- Artificial Intelligence
- Private Company
website: https://www.nasdaqprivatemarket.com/company/vector-flow/
---
