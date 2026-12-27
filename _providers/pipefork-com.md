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
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Pipefork provides an AI‑powered API builder via the Model Context Protocol (MCP). No OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contracts are published.
  name: Pipefork API
  slug: pipefork-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/pipefork-com/mcp/pipefork-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pipefork-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pipefork-com/well-known/pipefork-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pipefork-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pipefork-com/hosts/pipefork-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pipefork-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pipefork-com/vendors/pipefork-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pipefork-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pipefork.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pipefork.com/legal/privacy
- group: auth
  href: https://artifacts.apis.io/pipefork-com/security/pipefork-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pipefork-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pipefork.com/
- group: commercial
  href: https://artifacts.apis.io/pipefork-com/terms/pipefork-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pipefork-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pipefork-com/privacy/pipefork-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pipefork-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pipefork-com/eligibility/pipefork-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pipefork-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pipefork-com/ai-preferences/pipefork-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pipefork-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pipefork-com/data-license/pipefork-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pipefork-com-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: No OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contracts were found at standard locations.
  evidence:
  - status: 404
    url: https://api.pipefork.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: Pipefork is an AI‑powered API builder that lets developers compose, transform, and secure multiple APIs through the Model Context Protocol (MCP). With a browser‑based interface, users can create endpoints, integrate AI agents, apply API key protection, and deploy instantly. Features include AI‑driven endpoint creation, multi‑API composition, response transformation, and built‑in security, enabling rapid development of integrated services without writing code.
image: https://www.pipefork.com/pipefork-og.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.pipefork.com.
  name: pipefork-com MCP Server
  slug: pipefork-com-mcp-yml
modified: '2026-10-30'
name: pipefork-com
nav: Providers
network: true
overview: pipefork-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, API Builder, Artificial Intelligence, MCP, and Low-Code.
plans:
- name: pipefork-com Plans Pricing
  plan_count: 0
  slug: pipefork-com-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: pipefork-com Rate Limits
  slug: pipefork-com-rate-limits
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.4
  coverage:
    artifact_dirs: 25
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.4
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pipefork-com/pipefork-com-2026-11-03T141244.png
security:
- kind: authentication
  name: pipefork-com Authentication
  slug: pipefork-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: pipefork-com Domain Security
  slug: pipefork-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pipefork-com
tags:
- Company
- API Builder
- Artificial Intelligence
- MCP
- Low-Code
- Integration
website: https://pipefork.com/
---
