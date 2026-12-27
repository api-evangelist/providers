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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 30.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: OneGrep Agentic Access
  operation_count: 64
  slug: onegrep-agentic-access
  summary_line: 64 operations · 21 acting
api_count: 1
apis:
- baseURL: https://api.onegrep.dev
  baseurl_source: declared
  description: The account API from OneGrep, for account.
  name: OneGrep Account API
  slug: onegrep-account-api
- baseURL: https://api.onegrep.dev
  baseurl_source: declared
  description: The Ai.txt API from OneGrep, for ai.txt.
  name: OneGrep Ai.txt API
  slug: onegrep-ai-txt-api
- baseURL: https://api.onegrep.dev
  baseurl_source: declared
  description: The audit API from OneGrep, for audit.
  name: OneGrep Audit API
  slug: onegrep-audit-api
- baseURL: https://api.onegrep.dev
  baseurl_source: declared
  description: The flags API from OneGrep, for flags.
  name: OneGrep Flags API
  slug: onegrep-flags-api
- baseURL: https://api.onegrep.dev
  baseurl_source: declared
  description: The Health API from OneGrep, for health.
  name: OneGrep Health API
  slug: onegrep-health-api
- baseURL: https://api.onegrep.dev
  baseurl_source: declared
  description: The integrations API from OneGrep, for integrations.
  name: OneGrep Integrations API
  slug: onegrep-integrations-api
- baseURL: https://api.onegrep.dev
  baseurl_source: declared
  description: The policies API from OneGrep, for policies.
  name: OneGrep Policies API
  slug: onegrep-policies-api
- baseURL: https://api.onegrep.dev
  baseurl_source: declared
  description: The providers API from OneGrep, for providers.
  name: OneGrep Providers API
  slug: onegrep-providers-api
- baseURL: https://api.onegrep.dev
  baseurl_source: declared
  description: The sdk API from OneGrep, for sdk.
  name: OneGrep SDK API
  slug: onegrep-sdk-api
- baseURL: https://api.onegrep.dev
  baseurl_source: declared
  description: The search API from OneGrep, for search.
  name: OneGrep Search API
  slug: onegrep-search-api
- baseURL: https://api.onegrep.dev
  baseurl_source: declared
  description: The secrets API from OneGrep, for secrets.
  name: OneGrep Secrets API
  slug: onegrep-secrets-api
- baseURL: https://api.onegrep.dev
  baseurl_source: declared
  description: The servers API from OneGrep, for servers.
  name: OneGrep Servers API
  slug: onegrep-servers-api
- baseURL: https://api.onegrep.dev
  baseurl_source: declared
  description: The strategy API from OneGrep, for strategy.
  name: OneGrep Strategy API
  slug: onegrep-strategy-api
- baseURL: https://api.onegrep.dev
  baseurl_source: declared
  description: The toolprints API from OneGrep, for toolprints.
  name: OneGrep Toolprints API
  slug: onegrep-toolprints-api
- baseURL: https://api.onegrep.dev
  baseurl_source: declared
  description: The tools API from OneGrep, for tools.
  name: OneGrep Tools API
  slug: onegrep-tools-api
artifact_total: 33
common:
- group: agent
  href: https://artifacts.apis.io/onegrep/agentic-access/onegrep-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/onegrep-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/onegrep/rules/onegrep-rules.yml
  title: ''
  type: Spectral
  url: rules/onegrep-rules.yml
- group: design
  href: https://artifacts.apis.io/onegrep/json-ld/onegrep-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/onegrep-context.jsonld
- group: design
  href: https://artifacts.apis.io/onegrep/vocabulary/onegrep-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/onegrep-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/onegrep/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/onegrep/data-model/onegrep-data-model.yml
  title: ''
  type: DataModel
  url: data-model/onegrep-data-model.yml
- group: build
  href: https://artifacts.apis.io/onegrep/cli/onegrep-cli.yml
  title: ''
  type: CLI
  url: cli/onegrep-cli.yml
- group: operate
  href: https://artifacts.apis.io/onegrep/changelog/onegrep-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/onegrep-changelog.yml
- group: design
  href: https://artifacts.apis.io/onegrep/conventions/onegrep-conventions.yml
  title: ''
  type: Conventions
  url: conventions/onegrep-conventions.yml
- group: start
  href: https://artifacts.apis.io/onegrep/sandbox/onegrep-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/onegrep-sandbox.yml
- group: design
  href: https://artifacts.apis.io/onegrep/lifecycle/onegrep-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/onegrep-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/onegrep/errors/onegrep-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/onegrep-problem-types.yml
- group: design
  href: https://artifacts.apis.io/onegrep/conformance/onegrep-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onegrep-conformance.yml
- group: build
  href: https://artifacts.apis.io/onegrep/mcp/onegrep-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/onegrep-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/onegrep/mcp/onegrep-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/onegrep-mcp.yml
- group: other
  href: https://artifacts.apis.io/onegrep/hosts/onegrep-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/onegrep-hosts.yml
- group: build
  href: https://artifacts.apis.io/onegrep/integrations/onegrep-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/onegrep-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/onegrep/vendors/onegrep-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/onegrep-vendors.yml
- group: build
  href: https://artifacts.apis.io/onegrep/packages/onegrep-packages.yml
  title: ''
  type: SDKs
  url: packages/onegrep-packages.yml
- group: build
  href: https://artifacts.apis.io/onegrep/packages/onegrep-packages.yml
  title: ''
  type: Packages
  url: packages/onegrep-packages.yml
- group: auth
  href: https://artifacts.apis.io/onegrep/authentication/onegrep-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onegrep-authentication.yml
- group: auth
  href: https://artifacts.apis.io/onegrep/security/onegrep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onegrep-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.toolprint.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/toolprint/sdk-ts/blob/main/packages/toolprint-sdk/docs/apiSpec.md
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/toolprint/sdk-ts/blob/main/packages/toolprint-sdk/docs/apiSpec.md
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/OneGrep/typescript-sdk#-getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/toolprint
- group: build
  title: GitHub (OneGrep)
  type: GitHubOrganization
  url: https://github.com/OneGrep
- group: company
  title: ''
  type: Blog
  url: https://blog.toolprint.ai/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/onegrep
- group: operate
  title: ''
  type: Support
  url: https://github.com/toolprint/sdk-ts/issues
created: '2026-12-23'
description: OneGrep, Inc. (Y Combinator W24, New York) builds infrastructure that helps AI agents select and use the right tools. Its OneGrep API, now shipped under the Toolprint.ai product name, provides semantic search over tools from MCP servers and tool-hosting providers such as Blaxel, Smithery and Composio, toolprints (declarative YAML blueprints for goal-driven tool usage), tool tagging, access policies with approval flows, secrets and audit logging, consumed through TypeScript SDKs and a CLI. The company also publishes open-source MCP servers including HyperTool MCP.
image: https://www.toolprint.ai/lovable-uploads/67ccefb0-2771-4121-82b4-dea2e9d85020.png
json_schemas:
- name: InitializeResponse
  property_count: 10
  slug: onegrep-initialize-response
- name: Policy
  property_count: 8
  slug: onegrep-policy
- name: RegisteredToolprint
  property_count: 10
  slug: onegrep-registered-toolprint
- name: ToolResource
  property_count: 12
  slug: onegrep-tool-resource
- name: Tool
  property_count: 6
  slug: onegrep-tool
- name: Toolprint
  property_count: 4
  slug: onegrep-toolprint-input
jsonld:
- class_count: 79
  name: Onegrep Context
  property_count: 158
  slug: onegrep-context
layout: provider
mcp_servers:
- description: 'HyperTool MCP is an open-source local MCP proxy: it connects to the MCP servers in a config file and dynamically exposes a persona-scoped toolset to the client. It does not front the OneGrep API, and '
  name: OneGrep / Toolprint MCP servers
  slug: onegrep-toolprint-mcp-servers
modified: '2026-12-23'
name: OneGrep
nav: Providers
network: true
overview: 'OneGrep publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Account API, Ai.txt API, Audit API, and 12 more. Tagged areas include Company, AI Agents, MCP, Tool Selection, and Developer Tools.


  The OneGrep catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OneGrep''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 24 more developer resources.'
plans:
- name: OneGrep Plans Pricing
  plan_count: 0
  slug: onegrep-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: OneGrep Rate Limits
  slug: onegrep-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: OneGrep API Rules
  rule_count: 48
  severity_counts:
    error: 31
    hint: 0
    info: 2
    warn: 15
  slug: onegrep-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 43.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.44
  coverage:
    artifact_dirs: 28
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 69.7
    developer_ergonomics: 71.5
    discoverability: 65.0
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: OneGrep Authentication
  slug: onegrep-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: OneGrep Domain Security
  slug: onegrep-domain-security
  summary_line: DNSSEC
skill_count: 4
skills:
- name: onegrep-get-tool-details
  slug: onegrep-get-tool-details
  url: https://artifacts.apis.io/onegrep/skills/onegrep-get-tool-details.md
- name: onegrep-manage-tool-custom-tags
  slug: onegrep-manage-tool-custom-tags
  url: https://artifacts.apis.io/onegrep/skills/onegrep-manage-tool-custom-tags.md
- name: onegrep-search-tools
  slug: onegrep-search-tools
  url: https://artifacts.apis.io/onegrep/skills/onegrep-search-tools.md
- name: onegrep-toolprints
  slug: onegrep-toolprints
  url: https://artifacts.apis.io/onegrep/skills/onegrep-toolprints.md
slug: onegrep
tags:
- Company
- AI Agents
- MCP
- Tool Selection
- Developer Tools
- DevOps
- SDK
- Semantic Search
website: https://www.toolprint.ai/
---
