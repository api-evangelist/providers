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
    consent_identity: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API reference not found; the provider offers a job board but no machine-readable API documentation is publicly available.
  name: Jobs in Sports Tech API
  slug: jobs-in-sports-tech
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/jobsinsportstech-com/llms/jobsinsportstech-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jobsinsportstech-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/jobsinsportstech-com/mcp/jobsinsportstech-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jobsinsportstech-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jobsinsportstech-com/well-known/jobsinsportstech-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jobsinsportstech-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jobsinsportstech-com/hosts/jobsinsportstech-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jobsinsportstech-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jobsinsportstech-com/vendors/jobsinsportstech-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jobsinsportstech-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/jobsinsportstech-com/security/jobsinsportstech-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobsinsportstech-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jobsinsportstech.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jobsinsportstech.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jobsinsportstech.com/terms
- group: operate
  title: ''
  type: Support
  url: https://jobsinsportstech.com/support
coverage:
  checked: '2026-11-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is publicly available despite a public website.
  evidence:
  - status: 405
    url: https://jobsinsportstech.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Jobs in Sports Tech operates a job board focused on the sports technology sector, aggregating over 2,600 live roles across 64 countries. The platform is run by XPND Ventures, which acts as the data controller. It offers job alerts via email, respects user privacy, does not sell personal data, and provides clear unsubscribe options. The site emphasizes data minimisation and compliance with GDPR, collecting only email, preferences, and basic location information to deliver relevant job notifications.
image: https://jobsinsportstech.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at jobsinsportstech.com.
  name: Jobs in Sports Tech MCP Server
  slug: jobsinsportstech-com-mcp-yml
modified: '2026-11-12'
name: Jobs in Sports Tech
nav: Providers
network: true
overview: 'Jobs in Sports Tech is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Job, Sports Tech, Job Board, Recruiting, and Technology.


  Jobs in Sports Tech''s developer surface includes support and 9 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.19
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jobsinsportstech-com/jobsinsportstech-com-2026-12-08T221924.png
security:
- kind: domain-security
  name: Jobs in Sports Tech Domain Security
  slug: jobsinsportstech-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jobsinsportstech-com
tags:
- Job
- Sports Tech
- Job Board
- Recruiting
- Technology
website: https://jobsinsportstech.com/
---
