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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Graphify provides a hosted MCP server and a developer portal; no public OpenAPI spec was found.
  name: Graphify API
  slug: graphify-api
- baseURL: https://api.graphify.com
  baseurl_source: declared
  description: 'Graphify API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Graphify API
  slug: graphify-com-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/graphify-com/capabilities/graphify-com-capability-edges.yml
  title: Graphify Business Capability Map
  type: CapabilityMap
  url: capabilities/graphify-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/graphify-com/rate-limits/graphify-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/graphify-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/graphify-com/plans/graphify-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/graphify-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/graphify-com/rules/graphify-com-rules.yml
  title: ''
  type: Spectral
  url: rules/graphify-com-rules.yml
- group: design
  href: https://artifacts.apis.io/graphify-com/json-ld/graphify-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/graphify-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/graphify-com/vocabulary/graphify-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/graphify-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/graphify-com/data-model/graphify-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/graphify-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/graphify-com/cli/graphify-com-cli.yml
  title: ''
  type: CLI
  url: cli/graphify-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/graphify-com/changelog/graphify-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/graphify-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://graphify.com/security
- group: auth
  href: https://artifacts.apis.io/graphify-com/authentication/graphify-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/graphify-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/graphify-com/conformance/graphify-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/graphify-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/graphify-com/llms/graphify-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/graphify-com-llms.txt
- group: other
  href: https://artifacts.apis.io/graphify-com/a2a/graphify-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/graphify-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/graphify-com/mcp/graphify-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/graphify-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/graphify-com/well-known/graphify-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/graphify-com-security.txt
- group: agent
  href: https://artifacts.apis.io/graphify-com/well-known/graphify-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/graphify-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/graphify-com/hosts/graphify-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/graphify-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/graphify-com/vendors/graphify-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/graphify-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/graphify-com/packages/graphify-com-packages.yml
  title: ''
  type: SDKs
  url: packages/graphify-com-packages.yml
- group: build
  href: https://artifacts.apis.io/graphify-com/packages/graphify-com-packages.yml
  title: ''
  type: Packages
  url: packages/graphify-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://graphify.com/terms
- group: auth
  title: ''
  type: Security
  url: https://graphify.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://graphify.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://graphify.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Graphify-Labs
- group: operate
  title: ''
  type: ChangeLog
  url: https://graphify.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://graphify.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.graphify.com/reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.graphify.com/platform/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.graphify.com/
- group: auth
  href: https://artifacts.apis.io/graphify-com/security/graphify-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/graphify-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/graphify-com/security/graphify-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/graphify-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/graphify-com/security/graphify-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graphify-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://graphify.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/graphify-labs/graphify
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/graphify-labs/REAgraph
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/graphify-labs/graphify-codex-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/graphify-labs/graphify-claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/graphify-labs/graphify-mcp
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.graphify.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.graphify.com/.well-known/skills/index.json
coverage:
  checked: '2026-11-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discovered on any host despite documentation pages.
  evidence:
  - status: 404
    url: https://api.graphify.com/openapi.json
  - status: 200
    url: https://docs.graphify.com/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Graphify Labs builds shared context of codebase for agents and developers, grounded in real code. Open‑source core, backed by Y Combinator (S26). The platform provides a unified graph of APIs, SDKs and documentation, enabling AI agents to understand and interact with software ecosystems efficiently.
image: https://graphify.com/opengraph-image.png?opengraph-image.3ssypa_91yyrh.png
json_schemas:
- name: PostMcpRequest
  property_count: 4
  slug: graphify-com-post-mcp-request
- name: PostV1ReposRepositoryidTestImpactRequest
  property_count: 7
  slug: graphify-com-post-v1-repos-repositoryid-test-impact-request
- name: PostV1ReposRepositoryidTestImpactResponse
  property_count: 1
  slug: graphify-com-post-v1-repos-repositoryid-test-impact-response
jsonld:
- class_count: 3
  name: Graphify Com Context
  property_count: 12
  slug: graphify-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at graphify.com.
  name: Graphify MCP Server
  slug: graphify-com-mcp-yml
modified: '2026-11-10'
name: Graphify
nav: Providers
network: true
overview: 'Graphify is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Code Graph, Developer Tools, Source Code Analysis, Pull Request Review, and Open Source.


  The Graphify catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Graphify''s developer surface includes CLI, changelog, authentication, pricing, engineering blog, API reference, getting-started guide, and 35 more developer resources.'
plans:
- name: Graphify Plans Pricing
  plan_count: 4
  slug: graphify-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 4
  name: Graphify Rate Limits
  slug: graphify-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Graphify API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: graphify-com-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    base: 51.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.43
  coverage:
    artifact_dirs: 26
    catalog_earned: 78.8
    catalog_earned_first_party: 24.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 26.1
    developer_ergonomics: 64.4
    discoverability: 76.7
    operational_transparency: 57.1
  previous_composite: 54.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/graphify-com/graphify-com-2026-12-08T213334.png
security:
- kind: authentication
  name: Graphify Authentication
  slug: graphify-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Graphify Domain Security
  slug: graphify-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Graphify Vulnerability Disclosure
  slug: graphify-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Graphify Trust Center
  slug: graphify-com-trust-center
  summary_line: SOC 2
slug: graphify-com
tags:
- Code Graph
- Developer Tools
- Source Code Analysis
- Pull Request Review
- Open Source
- Hosted Service
website: https://graphify.com/
---
