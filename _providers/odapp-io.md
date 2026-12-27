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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server for Odapp.io. Lets an AI assistant list and fetch book campaigns, list generated campaign assets, read campaign analytics (listening-page events, CTA clicks, captured
  name: Odapp Publishing Tools MCP Server
  slug: odapp-publishing-tools-mcp
artifact_total: 6
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.odapp.io/
- group: design
  href: https://artifacts.apis.io/odapp-io/conventions/odapp-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/odapp-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/odapp-io/authentication/odapp-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/odapp-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/odapp-io/mcp/odapp-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/odapp-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/odapp-io/hosts/odapp-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/odapp-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/odapp-io/integrations/odapp-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/odapp-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/odapp-io/security/odapp-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/odapp-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://odapp.io/
- group: docs
  title: ''
  type: Documentation
  url: https://odapp.io/mcp-guide.html
created: '2026-12-25'
description: Odapp.io is an author workspace that turns manuscripts (DOCX, TXT or Markdown) into tuned AI-narrated audiobooks, translated editions, listening pages and launch-ready marketing assets, with a manuscript formatter for ebook and paperback interiors and a curated audiobook store. It publishes a remote Model Context Protocol server, "Odapp Publishing Tools", at https://odapp.io/mcp that lets an AI assistant inspect book campaigns, review generated assets and analytics, prepare a campaign brief, retrieve export metadata and estimate action costs; tool discovery is public and every tool call requires a scoped, account-owned Odapp agent session ID sent as a Bearer token. The MCP surface exposes no paid generation or external publishing.
image: https://odapp.io/assets/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at odapp.io over streamable HTTP requiring an API key; 7 tools listed.
  name: Odapp Publishing Tools
  slug: odapp
modified: '2026-12-25'
name: Odapp.io
nav: Providers
network: true
overview: 'Odapp.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Audiobooks, Publishing, Text-to-Speech, and MCP.


  Odapp.io''s developer surface includes authentication, documentation, and 7 more developer resources.'
plans:
- name: Odapp.io Plans Pricing
  plan_count: 0
  slug: odapp-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Odapp.io Rate Limits
  slug: odapp-io-rate-limits
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 17.9
      score: 5.6
      weight: 0.15
    base: 12.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.03
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 68.3
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Odapp.io Authentication
  slug: odapp-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Odapp.io Domain Security
  slug: odapp-io-domain-security
  summary_line: TLSv1.3
slug: odapp-io
tags:
- Company
- Audiobooks
- Publishing
- Text-to-Speech
- MCP
- Book Marketing
- Authors
website: https://odapp.io/
---
