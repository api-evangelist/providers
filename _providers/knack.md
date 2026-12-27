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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Knack Agentic Access
  operation_count: 6
  slug: knack-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- description: Resource-oriented REST API for managing records in Knack applications. Supports create, retrieve, update, and delete operations against specific objects or page views. All requests and responses use J
  name: Knack REST API
  slug: rest-api
- baseURL: https://api.knack.com/v1
  baseurl_source: declared
  description: CRUD operations on records via object endpoints
  name: Knack Object Records API
  slug: knack-object-records-api
- baseURL: https://api.knack.com/v1
  baseurl_source: declared
  description: Operations on records via page view endpoints
  name: Knack View Records API
  slug: knack-view-records-api
artifact_total: 11
collections:
- collection_type: open
  name: Knack REST Object Records API
  slug: open-knack-object-records-api
- collection_type: open
  name: Knack REST Object Records View Records API
  slug: open-knack-view-records-api
- collection_type: open
  name: Knack REST API
  slug: open-knack
common:
- group: agent
  href: https://artifacts.apis.io/knack/agentic-access/knack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/knack-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/knack/security/knack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knack-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/knack/authentication/knack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/knack-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/knackhq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/knackhq
- group: company
  title: ''
  type: Website
  url: https://www.knack.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.knack.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.knack.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://dashboard.knack.com/sign-up
- group: operate
  title: ''
  type: Support
  url: https://support.knack.com
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.knack.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.knack.com/blog/feed/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://mcp.knack.com/mcp
- group: docs
  title: MCP Documentation
  type: MCPDocumentation
  url: https://docs.knack.com/docs/mcp
created: '2026-05-11'
description: Knack is a no-code database and application platform that lets users build custom web applications from structured data without writing code. The platform combines a relational database, forms, search, charts, and user access controls with embeddable pages. Knack offers a resource-oriented REST API with predictable URLs for creating, retrieving, updating, and deleting records, authenticated via an Application ID and REST API key.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/knack.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-09-06'
name: Knack
nav: Providers
network: true
overview: 'Knack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Object Records API, View Records API, and 1 more. Tagged areas include No-Code, Database, Application Builder, Low-Code, and Web Applications.


  The Knack catalog on APIs.io includes 1 Spectral governance ruleset.


  Knack''s developer surface includes authentication, documentation, pricing, signup flow, support, engineering blog, and 8 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Knack API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: knack-rules
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.88
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 59.0
    developer_ergonomics: 32.6
    discoverability: 71.7
    operational_transparency: 4.8
  previous_composite: 32.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/knack/knack-2026-06-20T184106.png
security:
- kind: authentication
  name: Knack Authentication
  slug: knack-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Knack Domain Security
  slug: knack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: knack
tags:
- No-Code
- Database
- Application Builder
- Low-Code
- Web Applications
website: https://www.knack.com
---
