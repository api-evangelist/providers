---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    auth_clarity: bearer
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Docmill document generation API: list templates and built-in starters, render a template with JSON data into a PDF, DOCX or XLSX file, create a template from a plain-language prompt, and read monthly '
  name: Docmill API
  slug: docmill-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/docmill-io/authentication/docmill-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/docmill-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/docmill-io/mcp/docmill-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/docmill-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/docmill-io/hosts/docmill-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/docmill-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/docmill-io/security/docmill-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docmill-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docmill.io/
created: '2026-12-24'
description: Docmill is a document generation service that renders reusable templates with JSON data into PDF, DOCX and XLSX files. Its API at api.docmill.io, authenticated with a bearer API key, lists account templates and built-in starters (invoice, quote, report, certificate), generates documents, creates templates from a plain-language description, and reports monthly document usage. Docmill publishes an official stdio MCP server, @docmill/mcp-server, listed in the MCP Registry as io.docmill/mcp-server.
layout: provider
mcp_servers:
- description: Generate PDF, DOCX, and XLSX documents from JSON data and create reusable templates via Docmill
  name: Docmill MCP Server
  slug: io-docmill-mcp-server
modified: '2026-12-25'
name: Docmill
nav: Providers
network: true
overview: 'Docmill is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Document Generation, PDF, Templates, and MCP.


  Docmill''s developer surface includes authentication and 4 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 8.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.26
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 61.7
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Docmill Authentication
  slug: docmill-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Docmill Domain Security
  slug: docmill-io-domain-security
  summary_line: no transport/DNS hardening detected
slug: docmill-io
tags:
- Company
- Document Generation
- PDF
- Templates
- MCP
- DOCX
- XLSX
website: https://docmill.io/
---
