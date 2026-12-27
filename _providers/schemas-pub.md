---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    error_semantics: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for the Schemas.Pub registry. Search public schemas by keyword or JSON Schema $id, resolve a $id to its definition file URL, and create or update schemas by posting a Schemas.Pub manifest. Ev
  name: Schemas.Pub Registry API
  slug: registry
- description: 'Remote Model Context Protocol server over Streamable HTTP that lets MCP clients search schemas, read schema manifests as resources, and create, update and delete their own schemas. Protected by OAuth '
  name: Schemas.Pub MCP Server
  slug: mcp
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/schemas-pub/conventions/schemas-pub-conventions.yml
  title: ''
  type: Conventions
  url: conventions/schemas-pub-conventions.yml
- group: auth
  href: https://artifacts.apis.io/schemas-pub/authentication/schemas-pub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/schemas-pub-authentication.yml
- group: auth
  href: https://artifacts.apis.io/schemas-pub/scopes/schemas-pub-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/schemas-pub-scopes.yml
- group: design
  href: https://artifacts.apis.io/schemas-pub/errors/schemas-pub-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/schemas-pub-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/schemas-pub/mcp/schemas-pub-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/schemas-pub-mcp.yml
- group: agent
  href: https://artifacts.apis.io/schemas-pub/well-known/schemas-pub-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/schemas-pub-well-known.yml
- group: other
  href: https://artifacts.apis.io/schemas-pub/hosts/schemas-pub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/schemas-pub-hosts.yml
- group: other
  href: https://artifacts.apis.io/schemas-pub/vendors/schemas-pub-vendors.yml
  title: ''
  type: Vendors
  url: vendors/schemas-pub-vendors.yml
- group: auth
  href: https://artifacts.apis.io/schemas-pub/security/schemas-pub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/schemas-pub-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://schemas.pub
- group: docs
  title: ''
  type: Documentation
  url: https://schemas.pub/docs/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://schemas.pub/docs/api
- group: company
  title: ''
  type: About
  url: https://schemas.pub/about
- group: start
  title: ''
  type: SignUp
  url: https://schemas.pub/account/signup/
- group: start
  title: ''
  type: Login
  url: https://schemas.pub/account/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://schemas.pub/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://schemas.pub/privacy
- group: operate
  title: Contact form
  type: Support
  url: https://docs.google.com/forms/d/1yPMuDri2VLWdv0WW6gj_GPA7xOSg-Nqc7_nfTJmabQg
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dtinit
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/dtinit/schemaindex
- group: other
  title: ''
  type: ParentCompany
  url: https://dtinit.org
created: '2026-12-10'
description: Schemas.Pub is a public schema registry and directory, run as a pilot project of the Data Transfer Initiative, that links to and indexes data schemas (JSON Schema, XML Schema and others) from open source projects, standards bodies, consortiums and companies. It issues persistent schema IDs under https://id.schemas.pub for use in a JSON Schema $id, and offers an authenticated REST API and a remote OAuth-protected MCP server for searching, looking up, creating and updating schema manifests, with the aim of promoting interoperable data exchange, especially for personal data portability.
layout: provider
mcp_servers:
- description: Remote MCP server at schemas.pub over streamable HTTP requiring OAuth; 4 tools listed.
  name: Schemas.Pub MCP
  slug: schemas-pub-mcp
modified: '2026-12-10'
name: Schemas.Pub
nav: Providers
network: true
overview: 'Schemas.Pub is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Schema, JSON Schema, Schema Registry, Data Portability, and Interoperability.


  Schemas.Pub''s developer surface includes authentication, documentation, API reference, signup flow, support, and 16 more developer resources.'
random_paper: 32
scopes:
- name: Schemas.Pub Scopes
  scope_count: 1
  slug: schemas-pub-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 15.1
      score: 22.2
      weight: 0.15
    base: 21.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.4
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.4
    catalog_earned_first_party: 0.0
    catalog_gap: 74.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 8.6
    developer_ergonomics: 32.6
    discoverability: 65.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Schemas.Pub Authentication
  slug: schemas-pub-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Schemas.Pub Domain Security
  slug: schemas-pub-domain-security
  summary_line: TLSv1.3
slug: schemas-pub
tags:
- Schema
- JSON Schema
- Schema Registry
- Data Portability
- Interoperability
- Data Standards
- MCP
- Persistent Identifiers
website: https://schemas.pub
---
