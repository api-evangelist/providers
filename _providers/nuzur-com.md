---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: nuzur provides a visual database schema design tool with code generation and deployment capabilities. Documentation is at https://nuzur.com/docs
  name: nuzur API
  slug: nuzur-api
- description: 'nuzur API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: nuzur API
  slug: nuzur-com-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/nuzur-com/vendors/nuzur-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nuzur-com-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/nuzur-com/plans/nuzur-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nuzur-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nuzur-com/rules/nuzur-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nuzur-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nuzur-com/json-ld/nuzur-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nuzur-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nuzur-com/vocabulary/nuzur-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nuzur-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nuzur-com/data-model/nuzur-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nuzur-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/nuzur-com/cli/nuzur-com-cli.yml
  title: ''
  type: CLI
  url: cli/nuzur-com-cli.yml
- group: design
  href: https://artifacts.apis.io/nuzur-com/conformance/nuzur-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nuzur-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nuzur-com/llms/nuzur-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nuzur-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nuzur-com/mcp/nuzur-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nuzur-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nuzur-com/well-known/nuzur-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nuzur-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nuzur-com/hosts/nuzur-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nuzur-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nuzur.com/terms
- group: operate
  title: ''
  type: Support
  url: https://nuzur.com/support
- group: start
  title: ''
  type: SignUp
  url: https://nuzur.com/go/register?lang=en&source=home-hero
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nuzur.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://nuzur.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mklfarha
- group: docs
  title: ''
  type: Documentation
  url: https://nuzur.com/docs
- group: company
  title: ''
  type: Blog
  url: https://nuzur.com/blog
- group: auth
  href: https://artifacts.apis.io/nuzur-com/security/nuzur-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuzur-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nuzur.com/
coverage:
  checked: '2026-11-19'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://nuzur.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: nuzur provides a visual database schema design tool with Go backend code generation and deployment capabilities. Users can design schemas, track changes, generate production-ready Go code, and deploy it to their own servers with a single command. The platform emphasizes simplicity, flexibility, and self-hosted deployment, catering to developers seeking control over their backend infrastructure.
image: https://nuzur.com/nuzur-large.png
json_schemas:
- name: PostSignRequest
  property_count: 2
  slug: nuzur-com-post-sign-request
- name: PostSignResponse
  property_count: 1
  slug: nuzur-com-post-sign-response
- name: PostUploadRequest
  property_count: 1
  slug: nuzur-com-post-upload-request
- name: PostUploadResponse
  property_count: 2
  slug: nuzur-com-post-upload-response
jsonld:
- class_count: 4
  name: Nuzur Com Context
  property_count: 4
  slug: nuzur-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at ccmcp.nuzur.com requiring OAuth.
  name: nuzur MCP Server
  slug: nuzur-com-mcp-yml
modified: '2026-11-19'
name: nuzur
nav: Providers
network: true
overview: 'nuzur is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Database Schema Design, Go Backend, Code Generation, Deploy, and AI Agents.


  The nuzur catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  nuzur''s developer surface includes CLI, support, signup flow, pricing, documentation, engineering blog, and 16 more developer resources.'
plans:
- name: nuzur Plans Pricing
  plan_count: 3
  slug: nuzur-com-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: nuzur API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: nuzur-com-rules
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 32.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.04
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 25.6
    discoverability: 66.7
    operational_transparency: 4.8
  previous_composite: 33.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: nuzur Domain Security
  slug: nuzur-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nuzur-com
tags:
- Database Schema Design
- Go Backend
- Code Generation
- Deploy
- AI Agents
- Open Source
website: https://nuzur.com/
---
