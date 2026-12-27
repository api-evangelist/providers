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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 5.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/theyond-com/llms/theyond-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theyond-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/theyond-com/mcp/theyond-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/theyond-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/theyond-com/hosts/theyond-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theyond-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/theyond-com/vendors/theyond-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/theyond-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/theyond
- group: auth
  href: https://artifacts.apis.io/theyond-com/security/theyond-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theyond-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theyond.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theyond.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theyond.com/terms
coverage:
  checked: '2026-11-26'
  detail: API reference URL https://theyond.com/api returned 404 and no OpenAPI spec was found on api.theyond.com.
  evidence:
  - status: 404
    url: https://theyond.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Theyond is an HR‑tech job aggregation platform that lists live job postings from employer boards without requiring user accounts or résumé uploads. Built by industry veterans, it aims to simplify hiring by directing candidates straight to source listings, emphasizing privacy and a no‑fluff experience.
image: https://theyond.com/share.png
layout: provider
mcp_servers:
- description: Remote MCP server at theyond.com.
  name: Theyond MCP Server
  slug: theyond-com-mcp-yml
modified: '2026-11-26'
name: Theyond
nav: Providers
network: true
overview: Theyond is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Human Resources, Job, Aggregator, Recruiting, and Platform.
random_paper: 7
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 18.8
      score: 9.6
      weight: 0.15
    base: 9.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.47
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Theyond Domain Security
  slug: theyond-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: theyond-com
tags:
- Human Resources
- Job
- Aggregator
- Recruiting
- Platform
website: https://theyond.com/
---
