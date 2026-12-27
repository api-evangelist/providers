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
api_count: 0
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/usemesh-com/conformance/usemesh-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usemesh-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usemesh-com/llms/usemesh-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usemesh-com-llms.txt
- group: other
  href: https://artifacts.apis.io/usemesh-com/hosts/usemesh-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/usemesh-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/usemesh-com/integrations/usemesh-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/usemesh-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/usemesh-com/vendors/usemesh-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/usemesh-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/usemesh-com/security/usemesh-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usemesh-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.usemesh.com/
- group: company
  title: ''
  type: Blog
  url: https://www.usemesh.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.usemesh.com/
- group: start
  title: ''
  type: Login
  url: https://app.usemesh.com/
- group: operate
  title: ''
  type: FAQ
  url: https://usemesh.com/faq
- group: start
  title: ''
  type: Demo
  url: https://usemesh.com/demo
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.usemesh.com/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usemesh
created: '2026-12-24'
description: Mesh is accrual automation software for finance and accounting teams, backed by Y Combinator (W25). It replaces manual accrual and prepaid spreadsheets with auditable, policy-driven scripts built on procurement, accounts payable and contract data, aggregating signals from systems such as the procurement platform, AP inbox, Slack and Teams to identify which vendors need an accrual each period and flag only the exceptions that need review, with formulas and supporting evidence embedded in every entry for month-end close. Mesh targets Controllers, Accounting Managers and CFOs at mid-market companies. No public developer API, documentation or developer portal is published on usemesh.com.
image: https://usemesh.com/assets/og/og-hero.jpg
layout: provider
modified: '2026-12-24'
name: Mesh
nav: Providers
network: true
overview: 'Mesh is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounting, Accrual Automation, Finance, and Month-End Close.


  Mesh''s developer surface includes engineering blog, FAQ, and 12 more developer resources.'
plans:
- name: Mesh Plans Pricing
  plan_count: 0
  slug: usemesh-com-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Mesh Rate Limits
  slug: usemesh-com-rate-limits
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 9.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.91
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mesh Domain Security
  slug: usemesh-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: usemesh-com
tags:
- Company
- Accounting
- Accrual Automation
- Finance
- Month-End Close
- Accounts Payable
- Procurement
- Y Combinator
website: https://www.usemesh.com/
---
