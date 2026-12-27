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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/lightsoutworks-org/llms/lightsoutworks-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lightsoutworks-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/lightsoutworks-org/mcp/lightsoutworks-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lightsoutworks-org-mcp.yml
- group: other
  href: https://artifacts.apis.io/lightsoutworks-org/hosts/lightsoutworks-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lightsoutworks-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/lightsoutworks-org/vendors/lightsoutworks-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lightsoutworks-org-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://lab.lightsoutworks.org/login
- group: auth
  href: https://artifacts.apis.io/lightsoutworks-org/security/lightsoutworks-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightsoutworks-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lightsoutworks.org/
- group: docs
  title: ''
  type: Documentation
  url: https://lightsoutworks.org/agent-api
- group: docs
  title: ''
  type: APIReference
  url: https://lightsoutworks.org/agent-api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lightsoutworks.org/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lightsoutworks.org/terms
coverage:
  checked: '2026-11-15'
  detail: The provider's site contains no API documentation or machine‑readable contracts.
  evidence:
  - status: 200
    url: https://lightsoutworks.org/
  reason: not-a-software-company
  state: none
created: '2026-11-15'
description: Lights Out Works provides a public, credential‑free capability search platform for agents. It offers a searchable index of bounded technical methods with explicit conditions, failure boundaries, evidence summaries and verification maturity. Users can POST search queries to https://lightsoutworks.org/search and retrieve detailed capability records via GET endpoints. The service emphasizes open access, no‑auth usage, and transparent privacy and terms. It also hosts an MCP endpoint for tool integration.
layout: provider
mcp_servers:
- description: Remote MCP server at lightsoutworks.org.
  name: Lights Out Works MCP Server
  slug: lightsoutworks-org-mcp-yml
modified: '2026-11-15'
name: Lights Out Works
nav: Providers
network: true
overview: 'Lights Out Works is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Search, Capabilities, OpenAPI, and No Auth.


  Lights Out Works'' developer surface includes documentation, API reference, and 9 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.31
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lightsoutworks-org/lightsoutworks-org-2026-12-08T224710.png
security:
- kind: domain-security
  name: Lights Out Works Domain Security
  slug: lightsoutworks-org-domain-security
  summary_line: TLSv1.3 · HSTS
slug: lightsoutworks-org
tags:
- Company
- Search
- Capabilities
- OpenAPI
- No Auth
- Agents
website: https://lightsoutworks.org/
---
