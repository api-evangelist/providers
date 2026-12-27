---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    mcp_registry_listing: listed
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: TableThis provides an MCP‑based API for AI agents to read, write, and manage tables and documents. The API is accessed via the MCP endpoint and documented at the developer docs page.
  name: TableThis API
  slug: tablethis-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/tablethis-ai/mcp/tablethis-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tablethis-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tablethis-ai/well-known/tablethis-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tablethis-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/tablethis-ai/hosts/tablethis-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tablethis-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/tablethis-ai/vendors/tablethis-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tablethis-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.tablethis.ai/users/log-in
- group: auth
  href: https://artifacts.apis.io/tablethis-ai/security/tablethis-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tablethis-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tablethis.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.tablethis.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.tablethis.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://www.tablethis.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tablethis.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tablethis.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/tablethis-ai/terms/tablethis-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tablethis-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tablethis-ai/privacy/tablethis-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tablethis-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tablethis-ai/eligibility/tablethis-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tablethis-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tablethis-ai/ai-preferences/tablethis-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tablethis-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tablethis-ai/data-license/tablethis-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tablethis-ai-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: Docs provide MCP endpoint but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.tablethis.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: TableThis provides a shared database platform for AI‑built internal applications, offering typed tables and Markdown documentation that teams can collaborate on. It enables developers to connect large language models like Claude or Codex to a central data store, allowing AI assistants to read, write, and update information with version history and access controls. The service is free to start with 100 MB of storage and no credit card required, targeting teams that want to build internal tools powered by AI without managing infrastructure.
image: https://www.tablethis.ai/images/logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at www.tablethis.ai.
  name: tablethis-ai MCP Server
  slug: tablethis-ai-mcp-yml
modified: '2026-10-31'
name: tablethis-ai
nav: Providers
network: true
overview: 'tablethis-ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Database, Collaboration, Internal Apps, and Low-Code.


  tablethis-ai''s developer surface includes documentation, API reference, engineering blog, and 14 more developer resources.'
plans:
- name: tablethis-ai Plans Pricing
  plan_count: 0
  slug: tablethis-ai-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: tablethis-ai Rate Limits
  slug: tablethis-ai-rate-limits
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 19.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.92
  coverage:
    artifact_dirs: 26
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tablethis-ai/tablethis-ai-2026-11-03T144258.png
security:
- kind: authentication
  name: tablethis-ai Authentication
  slug: tablethis-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: tablethis-ai Domain Security
  slug: tablethis-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tablethis-ai
tags:
- Artificial Intelligence
- Database
- Collaboration
- Internal Apps
- Low-Code
website: https://tablethis.ai/
---
