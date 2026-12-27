---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 1
  name: Smithery Agentic Access
  operation_count: 61
  slug: smithery-agentic-access
  summary_line: 61 operations · 34 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.smithery.ai
  baseurl_source: declared
  description: The connect API from Smithery — 12 operation(s) for connect.
  name: Smithery Connect API
  slug: smithery-connect-api
- baseURL: https://api.smithery.ai
  baseurl_source: declared
  description: The connect.mcp API from Smithery — 1 operation(s) for connect.mcp.
  name: Smithery connect.mcp API
  slug: smithery-connect-mcp-api
- baseURL: https://api.smithery.ai
  baseurl_source: declared
  description: The domains API from Smithery — 2 operation(s) for domains.
  name: Smithery Domains API
  slug: smithery-domains-api
- baseURL: https://api.smithery.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from Smithery — 1 operation(s) for health.
  name: Smithery Health API
  slug: smithery-health-api
- baseURL: https://api.smithery.ai
  baseurl_source: declared
  description: The namespaces API from Smithery — 3 operation(s) for namespaces.
  name: Smithery Namespaces API
  slug: smithery-namespaces-api
- baseURL: https://api.smithery.ai
  baseurl_source: declared
  description: The organizations API from Smithery — 2 operation(s) for organizations.
  name: Smithery Organizations API
  slug: smithery-organizations-api
- baseURL: https://api.smithery.ai
  baseurl_source: declared
  conformant_ops: 0
  description: Browse the MCP server registry, manage server configuration, and handle deployments
  name: Smithery Servers API
  slug: smithery-servers-api
- baseURL: https://api.smithery.ai
  baseurl_source: declared
  conformant_ops: 0
  description: Discover and search reusable prompt-based skills for MCP servers
  name: Smithery Skills API
  slug: smithery-skills-api
- baseURL: https://api.smithery.ai
  baseurl_source: declared
  description: The tokens API from Smithery — 1 operation(s) for tokens.
  name: Smithery Tokens API
  slug: smithery-tokens-api
- description: API for the Smithery platform (MCP server registry, deployments, tools, and token management)
  name: Smithery API
  slug: smithery-api
artifact_total: 47
collections:
- collection_type: open
  name: Smithery Platform connect API
  slug: open-smithery-connect-api
- collection_type: open
  name: Smithery Platform connect connect.mcp API
  slug: open-smithery-connect-mcp-api
- collection_type: open
  name: Smithery Platform API
  slug: open-smithery-documented
- collection_type: open
  name: Smithery Platform connect domains API
  slug: open-smithery-domains-api
- collection_type: open
  name: Smithery Platform connect Health API
  slug: open-smithery-health-api
- collection_type: open
  name: Smithery Platform connect namespaces API
  slug: open-smithery-namespaces-api
- collection_type: open
  name: Smithery Platform connect organizations API
  slug: open-smithery-organizations-api
- collection_type: open
  name: Smithery Platform connect servers API
  slug: open-smithery-servers-api
- collection_type: open
  name: Smithery Platform connect skills API
  slug: open-smithery-skills-api
- collection_type: open
  name: Smithery Platform connect tokens API
  slug: open-smithery-tokens-api
- collection_type: open
  name: Smithery Platform API
  slug: open-smithery
common:
- group: design
  href: https://artifacts.apis.io/smithery/rules/smithery-rules.yml
  title: ''
  type: Spectral
  url: rules/smithery-rules.yml
- group: design
  href: https://artifacts.apis.io/smithery/rules/smithery-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/smithery-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/smithery/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/smithery/data-model/smithery-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smithery-data-model.yml
- group: design
  href: https://artifacts.apis.io/smithery/errors/smithery-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smithery-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smithery/conformance/smithery-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smithery-conformance.yml
- group: other
  href: https://artifacts.apis.io/smithery/overlays/smithery-health-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/smithery-health-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/smithery/well-known/smithery-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smithery-well-known.yml
- group: other
  href: https://artifacts.apis.io/smithery/hosts/smithery-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smithery-hosts.yml
- group: build
  href: https://artifacts.apis.io/smithery/integrations/smithery-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/smithery-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/smithery/vendors/smithery-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smithery-vendors.yml
- group: build
  href: https://artifacts.apis.io/smithery/packages/smithery-packages.yml
  title: ''
  type: Packages
  url: packages/smithery-packages.yml
- group: other
  href: https://artifacts.apis.io/smithery/capabilities/smithery-capability-edges.yml
  title: Smithery Business Capability Map
  type: CapabilityMap
  url: capabilities/smithery-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/smithery/plans/smithery-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smithery-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/smithery/rate-limits/smithery-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smithery-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/smithery/finops/smithery-finops.yml
  title: ''
  type: FinOps
  url: finops/smithery-finops.yml
- group: other
  href: https://artifacts.apis.io/smithery/vendor-facets/smithery-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/smithery-vendor-facets.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/smithery/overview
- group: agent
  href: https://artifacts.apis.io/smithery/agentic-access/smithery-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smithery-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/smithery/security/smithery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smithery-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/smithery/authentication/smithery-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smithery-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/smithery-ai
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/smithery-ai
- group: docs
  title: Smithery Documentation
  type: Documentation
  url: https://smithery.ai/docs
- group: build
  title: Smithery CLI
  type: CLI
  url: https://smithery.ai/docs/concepts/cli
- group: company
  title: Smithery Website
  type: Website
  url: https://smithery.ai/
- group: other
  title: Smithery Playground
  type: Playground
  url: https://smithery.ai/playground
- group: company
  title: Smithery Blog
  type: Blog
  url: https://smithery.ai/blog
- group: docs
  title: Smithery Skills Directory
  type: Documentation
  url: https://smithery.ai/skills
- group: auth
  title: API Keys
  type: Authentication
  url: https://smithery.ai/account/api-keys
- group: build
  title: TypeScript SDK
  type: SDKs
  url: https://github.com/smithery-ai/typescript-api
- group: build
  title: Smithery CLI GitHub Repository
  type: SDKs
  url: https://github.com/smithery-ai/cli
- group: build
  title: Smithery Cookbook
  type: SampleCode
  url: https://github.com/smithery-ai/smithery-cookbook
- group: docs
  title: MCP Concepts Documentation
  type: Documentation
  url: https://smithery.ai/docs/concepts/what_is_mcp
- group: docs
  title: Connect API — Deep Linking
  type: Documentation
  url: https://smithery.ai/docs/use/deep-linking
- group: docs
  title: Connect API — Token Scoping
  type: Documentation
  url: https://smithery.ai/docs/use/token-scoping
- group: docs
  title: Connect API — Uplink
  type: Documentation
  url: https://smithery.ai/docs/use/uplink
- group: docs
  title: Connect API — Listing Your Client
  type: Documentation
  url: https://smithery.ai/docs/use/listing_your_client
- group: docs
  title: Build — Publish MCP Server
  type: Documentation
  url: https://smithery.ai/docs/build/publish
- group: docs
  title: Build — Triggers
  type: Documentation
  url: https://smithery.ai/docs/build/triggers
- group: build
  title: Cookbook — TypeScript OAuth Client
  type: SampleCode
  url: https://smithery.ai/docs/cookbooks/typescript_oauth_client
- group: build
  title: Integration — Vercel AI SDK
  type: Integrations
  url: https://smithery.ai/docs/integrations/vercel_ai_sdk
- group: agent
  title: Smithery MCP Server (mcp.smithery.run)
  type: MCPServer
  url: https://mcp.smithery.run
- group: build
  title: agent.pw
  type: Tools
  url: https://github.com/smithery-ai/agent.pw
- group: agent
  title: mouseless
  type: MCPServer
  url: https://github.com/smithery-ai/mouseless
- group: build
  title: mcp-to-cli
  type: Tools
  url: https://github.com/smithery-ai/mcp-to-cli
- group: build
  title: workers-biscuit
  type: Tools
  url: https://github.com/smithery-ai/workers-biscuit
- group: build
  title: registry
  type: Tools
  url: https://github.com/smithery-ai/registry
created: '2025-08-19'
description: Smithery is a platform for discovering, deploying, and managing Model Context Protocol (MCP) servers and skills. It operates a public registry of community-built MCP extensions that AI agents can use to access external tools, data sources, and services, plus a Connect gateway that bundles connections in a namespace behind a single MCP endpoint at mcp.smithery.run. The platform exposes APIs for server registry browsing, server deployment, skill publishing, namespace management, scoped service tokens, connection lifecycle, trigger subscriptions, and an MCP transport endpoint for AI-agent integration.
examples:
- key_count: 2
  name: Smithery Create Connection Example
  slug: smithery-create-connection-example
- key_count: 2
  name: Smithery Create Service Token Example
  slug: smithery-create-service-token-example
- key_count: 2
  name: Smithery Get Server Example
  slug: smithery-get-server-example
- key_count: 2
  name: Smithery List Servers Example
  slug: smithery-list-servers-example
- key_count: 2
  name: Smithery List Skills Example
  slug: smithery-list-skills-example
- key_count: 2
  name: Smithery List Triggers Example
  slug: smithery-list-triggers-example
- key_count: 2
  name: Smithery Mcp Endpoint Example
  slug: smithery-mcp-endpoint-example
finops:
- has_sources: false
  method: generated
  name: Smithery Finops
  primary_unit: request
  service_category: API
  slug: smithery-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smithery.png
json_schemas:
- name: Smithery MCP Server
  property_count: 11
  slug: smithery-server
- name: Smithery Skill
  property_count: 8
  slug: smithery-skill
json_structures:
- name: Smithery Server Structure
  property_count: 0
  slug: smithery-server-structure
jsonld:
- class_count: 25
  name: Smithery Context
  property_count: 0
  slug: smithery-context
layout: provider
mcp_servers:
- description: Hosted MCP gateway endpoint that bundles all connections in a namespace behind a single URL
  name: Smithery MCP Server (mcp.smithery.run)
  slug: smithery-mcp-server-mcp-smithery-run
- description: 'Smithery-built tool: Rust MCP server for macOS desktop control'
  name: mouseless
  slug: mouseless
- description: Remote MCP server at mcp.smithery.ai over HTTP.
  name: Smithery MCP Server
  slug: smithery
modified: '2026-05-22'
name: Smithery
nav: Providers
network: true
overview: 'Smithery publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Connect API, connect.mcp API, Domains API, and 7 more. Tagged areas include Artificial Intelligence, LLM, MCP, AI Agents, and Developer Tools.


  The Smithery catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Smithery''s developer surface includes authentication, documentation, CLI, engineering blog, tooling, and 43 more developer resources.'
plans:
- name: Smithery Plans Pricing
  plan_count: 3
  slug: smithery-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Smithery Rate Limits
  slug: smithery-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Smithery — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: smithery-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Smithery API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 6
  slug: smithery-rules
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 42.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.8
  coverage:
    artifact_dirs: 37
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 31.8
    contract_quality: 80.0
    developer_ergonomics: 40.1
    discoverability: 80.0
    operational_transparency: 11.9
  previous_composite: 43.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 88.9
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/smithery/smithery-2026-08-17T081933.png
security:
- kind: authentication
  name: Smithery Authentication
  slug: smithery-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Smithery Domain Security
  slug: smithery-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: smithery-create-publish-server
  slug: smithery-create-publish-server
  url: https://artifacts.apis.io/smithery/skills/smithery-create-publish-server.md
- name: smithery-download-skill
  slug: smithery-download-skill
  url: https://artifacts.apis.io/smithery/skills/smithery-download-skill.md
- name: smithery-manage-api-keys
  slug: smithery-manage-api-keys
  url: https://artifacts.apis.io/smithery/skills/smithery-manage-api-keys.md
- name: smithery-namespaces-create-and-list
  slug: smithery-namespaces-create-and-list
  url: https://artifacts.apis.io/smithery/skills/smithery-namespaces-create-and-list.md
slug: smithery
tags:
- Artificial Intelligence
- LLM
- MCP
- AI Agents
- Developer Tools
- Registry
- Skills
- Tool Discovery
website: https://smithery.ai/
---
