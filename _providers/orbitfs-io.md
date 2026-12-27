---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://s3.orbitfs.io
  baseurl_source: declared
  description: S3-compatible API for Orbit drives. A drive is a bucket and a file path is an object key. Supports the bucket, object, listing, versioning and multipart operations file tools use, signed with AWS Sign
  name: Orbit S3-Compatible API
  slug: orbit-s3-api
- description: Remote MCP server that lets Claude Code, Cursor, Codex, VS Code and other MCP clients list, read, search and write Orbit drives, work in forks, compare and merge forks, undo agent runs, create checkpo
  name: Orbit MCP Server
  slug: orbit-mcp-server
artifact_total: 13
common:
- group: start
  title: ''
  type: Login
  url: https://app.orbitfs.io/login
- group: operate
  href: https://artifacts.apis.io/orbitfs-io/rate-limits/orbitfs-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/orbitfs-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/orbitfs-io/plans/orbitfs-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orbitfs-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/orbitfs-io/rules/orbitfs-io-rules.yml
  title: ''
  type: Spectral
  url: rules/orbitfs-io-rules.yml
- group: design
  href: https://artifacts.apis.io/orbitfs-io/json-ld/orbitfs-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/orbitfs-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/orbitfs-io/vocabulary/orbitfs-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/orbitfs-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/orbitfs-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/orbitfs-io/data-model/orbitfs-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/orbitfs-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/orbitfs-io/conventions/orbitfs-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/orbitfs-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/orbitfs-io/conventions/orbitfs-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/orbitfs-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/orbitfs-io/sandbox/orbitfs-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/orbitfs-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/orbitfs-io/authentication/orbitfs-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orbitfs-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/orbitfs-io/scopes/orbitfs-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/orbitfs-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/orbitfs-io/lifecycle/orbitfs-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/orbitfs-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/orbitfs-io/errors/orbitfs-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/orbitfs-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/orbitfs-io/conformance/orbitfs-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orbitfs-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/orbitfs-io/llms/orbitfs-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orbitfs-io-llms.txt
- group: build
  href: https://artifacts.apis.io/orbitfs-io/mcp/orbitfs-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/orbitfs-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/orbitfs-io/mcp/orbitfs-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/orbitfs-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/orbitfs-io/well-known/orbitfs-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orbitfs-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/orbitfs-io/hosts/orbitfs-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/orbitfs-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/orbitfs-io/integrations/orbitfs-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/orbitfs-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/orbitfs-io/vendors/orbitfs-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/orbitfs-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/orbitfs-io/security/orbitfs-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbitfs-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orbitfs.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.orbitfs.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.orbitfs.io/reference/limits
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.orbitfs.io/start/quickstart
- group: company
  title: ''
  type: Blog
  url: https://orbitfs.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://orbitfs.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orbitfs.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orbitfs.io/terms
- group: other
  title: ''
  type: X
  url: https://x.com/orbit_fs
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://orbitfs.io/privacy
created: '2026-12-25'
description: Orbit is a cloud drive for people and their AI agents, operated by Quadthink Labs Private Limited. Drives mount in Finder through a Mac app, open in a web file browser at app.orbitfs.io, and are reachable programmatically through an S3-compatible API at s3.orbitfs.io (AWS Signature Version 4, path-style addressing, with Orbit extensions for in-place byte edits, rename, version history, restore and zero-copy drive forks) and through a remote MCP server at mcp.orbitfs.io/mcp that agents reach over Streamable HTTP with OAuth. Every save is kept as a version, forks can be reviewed and merged, and agent runs can be undone.
image: https://orbitfs.io/assets/orbit-preview.png
json_schemas:
- name: PostUlsKeysRequest
  property_count: 6
  slug: orbitfs-io-post-uls-keys-request
- name: PostUlsKeysResponse
  property_count: 2
  slug: orbitfs-io-post-uls-keys-response
jsonld:
- class_count: 2
  name: Orbitfs Io Context
  property_count: 8
  slug: orbitfs-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.orbitfs.io over streamable HTTP requiring OAuth; 33 tools listed.
  name: Orbit MCP Server
  slug: orbit
modified: '2026-12-25'
name: Orbit
nav: Providers
network: true
overview: 'Orbit is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including S3-Compatible API, and 1 more. Tagged areas include Company, Cloud Storage, File Storage, S3 Compatible, and MCP.


  The Orbit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Orbit''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 27 more developer resources.'
plans:
- name: Orbit Plans Pricing
  plan_count: 4
  slug: orbitfs-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Orbit Rate Limits
  slug: orbitfs-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Orbit API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: orbitfs-io-rules
scopes:
- name: Orbit Scopes
  scope_count: 6
  slug: orbitfs-io-scopes
  summary_line: 6 scopes
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    base: 42.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.01
  coverage:
    artifact_dirs: 26
    catalog_earned: 76.8
    catalog_earned_first_party: 20.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 22.6
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Orbit Authentication
  slug: orbitfs-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Orbit Domain Security
  slug: orbitfs-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: mint-scoped-child-key
  slug: orbitfs-io-mint-scoped-child-key
  url: https://artifacts.apis.io/orbitfs-io/skills/orbitfs-io-mint-scoped-child-key.md
slug: orbitfs-io
tags:
- Company
- Cloud Storage
- File Storage
- S3 Compatible
- MCP
- AI Agents
- Version Control
website: https://orbitfs.io/
---
