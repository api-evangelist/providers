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
  href: https://artifacts.apis.io/docdeploy-io/hosts/docdeploy-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/docdeploy-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/docdeploy-io/vendors/docdeploy-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/docdeploy-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/docdeploy-io/security/docdeploy-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docdeploy-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docdeploy.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mrdulasolutions
coverage:
  checked: '2026-12-25'
  detail: Every DocDeploy host (docdeploy.io, www, app, api, docs) returns Vercel 404 DEPLOYMENT_NOT_FOUND and the MCP endpoint advertised in the official MCP Registry (https://mcp.docdeploy.io/mcp) fails its TLS handshake, so the product is no longer deployed; only its GitHub source repository (last push 2026-04-16) remains.
  evidence:
  - status: 404
    url: https://docdeploy.io/
  - status: 404
    url: https://app.docdeploy.io/
  - status: 404
    url: https://api.docdeploy.io/
  - status: 404
    url: https://docs.docdeploy.io/
  - status: 0
    url: https://mcp.docdeploy.io/mcp
  - status: 200
    url: https://github.com/mrdulasolutions/docdeploy
  reason: defunct
  state: none
created: '2026-12-24'
description: DocDeploy is a document hosting and encrypted agent-memory service built by MR Dula Enterprise, LLC (MR Dula Solutions). It converted uploaded documents (PDF, DOCX, PPTX, XLSX, HTML, CSV and more) into indexed Markdown and served them, along with multi-tenant persistent memory, to AI agents through a remote MCP server, with x402-style pay-per-use pricing. It was listed in the official MCP Registry as io.docdeploy.www/mcp-server. As of 2026-12-25 every DocDeploy host (docdeploy.io, www, app, api, docs) answers Vercel DEPLOYMENT_NOT_FOUND and the advertised MCP endpoint fails its TLS handshake, so the service is no longer operating; only its public source repository remains.
layout: provider
modified: '2026-12-25'
name: DocDeploy
nav: Providers
network: true
overview: DocDeploy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, MCP, Agent Memory, and Document Management.
random_paper: 24
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 5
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
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DocDeploy Domain Security
  slug: docdeploy-io-domain-security
  summary_line: TLSv1.3
slug: docdeploy-io
tags:
- Company
- Defunct
- MCP
- Agent Memory
- Document Management
- Markdown
- AI Agents
website: https://docdeploy.io/
---
