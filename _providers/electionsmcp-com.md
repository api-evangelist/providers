---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for ElectionsMCP platform providing AI‑powered election tools and data. Documentation is available at the developer portal.
  name: ElectionsMCP API
  slug: electionsmcp-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/electionsmcp-com/plans/electionsmcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/electionsmcp-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.electionsmcp.com/security
- group: agent
  href: https://artifacts.apis.io/electionsmcp-com/llms/electionsmcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/electionsmcp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/electionsmcp-com/well-known/electionsmcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/electionsmcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/electionsmcp-com/hosts/electionsmcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/electionsmcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/electionsmcp-com/vendors/electionsmcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/electionsmcp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.electionsmcp.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.electionsmcp.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.electionsmcp.com/privacy
- group: start
  title: ''
  type: Login
  url: https://www.electionsmcp.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.electionsmcp.com/
- group: auth
  href: https://artifacts.apis.io/electionsmcp-com/security/electionsmcp-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/electionsmcp-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/electionsmcp-com/security/electionsmcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/electionsmcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.electionsmcp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.electionsmcp.com/v3/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.electionsmcp.com/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.electionsmcp.com/#plans
coverage:
  checked: '2026-11-06'
  detail: Documentation is public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://dev.electionsmcp.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: ElectionsMCP provides AI‑powered tools for running political campaigns, tracking elections, modeling voter turnout, and publishing interactive maps. Users can leverage large language models such as Claude, Codex, and Cursor, or the native ElectionsMCP app to create scenarios, assign tasks, and generate detailed reports. The platform supports local‑grain modeling, real‑time updates, and collaborative workspaces for campaign teams, aiming to make election management more efficient and data‑driven.
image: https://www.electionsmcp.com/v3/assets/senate-control.png
layout: provider
modified: '2026-11-06'
name: ElectionsMCP
nav: Providers
network: true
overview: 'ElectionsMCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Elections, Artificial Intelligence, Campaign, and Data.


  ElectionsMCP''s developer surface includes documentation, getting-started guide, pricing, and 14 more developer resources.'
plans:
- name: ElectionsMCP Plans Pricing
  plan_count: 1
  slug: electionsmcp-com-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 23.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.0
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ElectionsMCP Domain Security
  slug: electionsmcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ElectionsMCP Trust Center
  slug: electionsmcp-com-trust-center
  summary_line: trust center published
slug: electionsmcp-com
tags:
- Company
- Elections
- Artificial Intelligence
- Campaign
- Data
website: https://www.electionsmcp.com/
---
