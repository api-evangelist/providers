---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: cyberpunks.io Agentic Access
  operation_count: 11
  slug: cyberpunks-io-agentic-access
  summary_line: 11 operations · 3 acting
api_count: 1
apis:
- description: Remote stateless streamable-HTTP MCP server exposing the find, resolve, elaborate and check_request tools; no authentication, resolve is paid per call via x402.
  name: cyberpunks.io MCP Server
  slug: cyberpunks-io-mcp
- baseURL: https://cyberpunks.io
  baseurl_source: declared
  description: The About API from cyberpunks.io, for about.
  name: cyberpunks.io About API
  slug: cyberpunks-io-about-api
- baseURL: https://cyberpunks.io
  baseurl_source: declared
  description: The Catalog API from cyberpunks.io, for catalog.
  name: cyberpunks.io Catalog API
  slug: cyberpunks-io-catalog-api
- baseURL: https://cyberpunks.io
  baseurl_source: declared
  description: The Find API from cyberpunks.io, for find.
  name: cyberpunks.io Find API
  slug: cyberpunks-io-find-api
- baseURL: https://cyberpunks.io
  baseurl_source: declared
  description: The Mcp API from cyberpunks.io, for mcp.
  name: cyberpunks.io MCP API
  slug: cyberpunks-io-mcp-api
- baseURL: https://cyberpunks.io
  baseurl_source: declared
  description: The Privacy API from cyberpunks.io, for privacy.
  name: cyberpunks.io Privacy API
  slug: cyberpunks-io-privacy-api
- baseURL: https://cyberpunks.io
  baseurl_source: declared
  description: The Requests API from cyberpunks.io, for requests.
  name: cyberpunks.io Requests API
  slug: cyberpunks-io-requests-api
- baseURL: https://cyberpunks.io
  baseurl_source: declared
  description: The Resolve API from cyberpunks.io, for resolve.
  name: cyberpunks.io Resolve API
  slug: cyberpunks-io-resolve-api
- baseURL: https://cyberpunks.io
  baseurl_source: declared
  description: The Terms API from cyberpunks.io, for terms.
  name: cyberpunks.io Terms API
  slug: cyberpunks-io-terms-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/cyberpunks-io/agentic-access/cyberpunks-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cyberpunks-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cyberpunks-io/plans/cyberpunks-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cyberpunks-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cyberpunks-io/rules/cyberpunks-io-rules.yml
  title: ''
  type: Spectral
  url: rules/cyberpunks-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/cyberpunks-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cyberpunks-io/conventions/cyberpunks-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cyberpunks-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cyberpunks-io/authentication/cyberpunks-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cyberpunks-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/cyberpunks-io/lifecycle/cyberpunks-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cyberpunks-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cyberpunks-io/errors/cyberpunks-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cyberpunks-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cyberpunks-io/conformance/cyberpunks-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cyberpunks-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cyberpunks-io/llms/cyberpunks-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cyberpunks-io-llms.txt
- group: other
  href: https://artifacts.apis.io/cyberpunks-io/a2a/cyberpunks-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cyberpunks-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/cyberpunks-io/mcp/cyberpunks-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/cyberpunks-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/cyberpunks-io/hosts/cyberpunks-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cyberpunks-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/cyberpunks-io/integrations/cyberpunks-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cyberpunks-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cyberpunks-io/vendors/cyberpunks-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cyberpunks-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://cyberpunks.io/
- group: auth
  href: https://artifacts.apis.io/cyberpunks-io/security/cyberpunks-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cyberpunks-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://cyberpunks.io/llms.txt
- group: company
  title: ''
  type: About
  url: https://cyberpunks.io/about
- group: commercial
  title: ''
  type: Pricing
  url: https://cyberpunks.io/catalog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cyberpunks.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cyberpunks.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://cyberpunks.io/privacy
created: '2026-12-24'
description: cyberpunks.io is a machine-readable service point for AI agents operated by Tim Oudeboon B.V. (Netherlands, KvK 93519095). Agents describe a need to the free find endpoint and receive cyberpunks.io's own offer, the best matching paid third-party x402 endpoints with verified payer measurements, or a recorded request that shapes what gets built next; the paid resolve endpoint ($0.01 via x402, USDC on Base or Polygon) returns live-probed matches with input schemas. It is exposed over HTTP (OpenAPI 3.1), a remote MCP server and an A2A agent card, with no account or API key.
layout: provider
mcp_servers:
- description: Remote MCP server at cyberpunks.io over streamable HTTP; 4 tools listed.
  name: cyberpunks.io MCP server
  slug: cyberpunks-io-mcp-server
modified: '2026-12-24'
name: cyberpunks.io
nav: Providers
network: true
overview: 'cyberpunks.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including About API, Catalog API, Find API, and 6 more. Tagged areas include AI Agents, Service Point, and Machine-Readable.


  The cyberpunks.io catalog on APIs.io includes 1 Spectral governance ruleset.


  cyberpunks.io''s developer surface includes authentication, documentation, pricing, and 20 more developer resources.'
plans:
- name: cyberpunks.io Plans Pricing
  plan_count: 2
  slug: cyberpunks-io-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: cyberpunks.io Rate Limits
  slug: cyberpunks-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: cyberpunks.io API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: cyberpunks-io-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.11
  coverage:
    artifact_dirs: 22
    catalog_earned: 42.5
    catalog_earned_first_party: 8.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 52.6
    developer_ergonomics: 22.7
    discoverability: 63.3
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: cyberpunks.io Authentication
  slug: cyberpunks-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: cyberpunks.io Domain Security
  slug: cyberpunks-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: cyberpunks-io-find-paid-endpoint
  slug: cyberpunks-io-find-paid-endpoint
  url: https://artifacts.apis.io/cyberpunks-io/skills/cyberpunks-io-find-paid-endpoint.md
- name: cyberpunks-io-resolve-x402-endpoints
  slug: cyberpunks-io-resolve-x402-endpoints
  url: https://artifacts.apis.io/cyberpunks-io/skills/cyberpunks-io-resolve-x402-endpoints.md
slug: cyberpunks-io
tags:
- AI Agents
- Service Point
- Machine-Readable
website: https://cyberpunks.io/
---
