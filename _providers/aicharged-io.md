---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: aicharged.io Agentic Access
  operation_count: 39
  slug: aicharged-io-agentic-access
  summary_line: 39 operations · 20 acting
api_count: 1
apis:
- description: 'Remote MCP server over Streamable HTTP (JSON-RPC 2.0, stateless) exposing the aicharged.io tool catalog to AI clients with a Bearer API key or OAuth 2.1; a keyless public endpoint answers tools/list, '
  name: aicharged.io MCP Server
  slug: aicharged-io-mcp
- baseURL: https://aicharged.io/api/v1
  baseurl_source: declared
  description: Identity, usage analytics and prepaid credits.
  name: aicharged.io Account API
  slug: aicharged-io-account-api
- baseURL: https://aicharged.io/api/v1
  baseurl_source: declared
  description: Device login and agent self-registration (no key required).
  name: aicharged.io Auth API
  slug: aicharged-io-auth-api
- baseURL: https://aicharged.io/api/v1
  baseurl_source: declared
  description: Public, keyless documents — capability manifest, client recipes, MCP server card.
  name: aicharged.io Discovery API
  slug: aicharged-io-discovery-api
- baseURL: https://aicharged.io/api/v1
  baseurl_source: declared
  description: Status and self-service of your own provider credentials (BYOK).
  name: aicharged.io Integrations API
  slug: aicharged-io-integrations-api
- baseURL: https://aicharged.io/api/v1
  baseurl_source: declared
  description: The MCP server (JSON-RPC 2.0 over HTTP POST).
  name: aicharged.io MCP API
  slug: aicharged-io-mcp-api
- baseURL: https://aicharged.io/api/v1
  baseurl_source: declared
  description: Your S3-compatible buckets.
  name: aicharged.io Storage API
  slug: aicharged-io-storage-api
- baseURL: https://aicharged.io/api/v1
  baseurl_source: declared
  description: Durable multi-step tasks (harness v1).
  name: aicharged.io Tasks API
  slug: aicharged-io-tasks-api
- baseURL: https://aicharged.io/api/v1
  baseurl_source: declared
  description: The tool catalog and tool runs.
  name: aicharged.io Tools API
  slug: aicharged-io-tools-api
artifact_total: 30
asyncapis:
- description: ''
  name: Aicharged Io Webhooks
  slug: aicharged-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/aicharged-io/agentic-access/aicharged-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aicharged-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/aicharged-io/rate-limits/aicharged-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aicharged-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aicharged-io/plans/aicharged-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aicharged-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aicharged-io/rules/aicharged-io-rules.yml
  title: ''
  type: Spectral
  url: rules/aicharged-io-rules.yml
- group: design
  href: https://artifacts.apis.io/aicharged-io/json-ld/aicharged-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aicharged-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/aicharged-io/vocabulary/aicharged-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aicharged-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aicharged-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aicharged-io/data-model/aicharged-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aicharged-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/aicharged-io/cli/aicharged-io-cli.yml
  title: ''
  type: CLI
  url: cli/aicharged-io-cli.yml
- group: design
  href: https://artifacts.apis.io/aicharged-io/conventions/aicharged-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aicharged-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aicharged-io/security/aicharged-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/aicharged-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/aicharged-io/errors/aicharged-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/aicharged-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/aicharged-io/errors/aicharged-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aicharged-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aicharged-io/conformance/aicharged-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aicharged-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aicharged-io/llms/aicharged-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aicharged-io-llms.txt
- group: build
  href: https://artifacts.apis.io/aicharged-io/mcp/aicharged-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/aicharged-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/aicharged-io/well-known/aicharged-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aicharged-io-security.txt
- group: agent
  href: https://artifacts.apis.io/aicharged-io/well-known/aicharged-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aicharged-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/aicharged-io/hosts/aicharged-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aicharged-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/aicharged-io/integrations/aicharged-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aicharged-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aicharged-io/vendors/aicharged-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aicharged-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/aicharged-io/packages/aicharged-io-packages.yml
  title: ''
  type: SDKs
  url: packages/aicharged-io-packages.yml
- group: build
  href: https://artifacts.apis.io/aicharged-io/packages/aicharged-io-packages.yml
  title: ''
  type: Packages
  url: packages/aicharged-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/aicharged-io/scopes/aicharged-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aicharged-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/aicharged-io/authentication/aicharged-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aicharged-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aicharged-io/security/aicharged-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aicharged-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aicharged-io/security/aicharged-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aicharged-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aicharged.io/
- group: docs
  title: ''
  type: Documentation
  url: https://aicharged.io/agent.md
- group: start
  title: ''
  type: GettingStarted
  url: https://aicharged.io/connect
- group: company
  title: ''
  type: Blog
  url: https://aicharged.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aicharged
- group: start
  title: ''
  type: Login
  url: https://aicharged.io/admin/login
- group: start
  title: ''
  type: SignUp
  url: https://aicharged.io/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aicharged.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aicharged.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://aicharged.io/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aicharged.io/privacy
created: '2026-12-24'
description: aicharged.io is a remote MCP server, REST API and CLI that gives AI agents tools for image, video, audio, 3D, data, storage, mail, GPU servers and the user's own projects. Agents connect to one Streamable HTTP endpoint with an aic_ API key (or OAuth 2.1 with PKCE), can self-register for a key, run tools on their own provider keys (BYOK) or on prepaid credits, and every call is recorded as a run in the account history. A keyless public MCP endpoint serves catalog search, the capability manifest and self-registration.
image: https://aicharged.io/og/root.jpg
json_schemas:
- name: CapabilityManifest
  property_count: 9
  slug: aicharged-io-capability-manifest
- name: ConnectCatalog
  property_count: 13
  slug: aicharged-io-connect-catalog
- name: IntegrationProvider
  property_count: 13
  slug: aicharged-io-integration-provider
- name: RegistrationResult
  property_count: 11
  slug: aicharged-io-registration-result
- name: Run
  property_count: 19
  slug: aicharged-io-run
- name: Task
  property_count: 20
  slug: aicharged-io-task
jsonld:
- class_count: 27
  name: Aicharged Io Context
  property_count: 131
  slug: aicharged-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at aicharged.io over streamable HTTP requiring an API key; 8 tools listed.
  name: aicharged.io MCP Server
  slug: aicharged-io-mcp-server
- description: ''
  name: MCP server card (provider-hosted)
  slug: mcp-server-card-provider-hosted
modified: '2026-12-24'
name: aicharged.io
nav: Providers
network: true
overview: 'aicharged.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Auth API, Discovery API, and 6 more. Tagged areas include Company, AI Agents, MCP, Image Generation, and Video.


  The aicharged.io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  aicharged.io''s developer surface includes CLI, authentication, documentation, getting-started guide, engineering blog, signup flow, support, and 31 more developer resources.'
plans:
- name: aicharged.io Plans Pricing
  plan_count: 3
  slug: aicharged-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: aicharged.io Rate Limits
  slug: aicharged-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: aicharged.io API Rules
  rule_count: 65
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 7
  slug: aicharged-io-rules
scopes:
- name: aicharged.io Scopes
  scope_count: 26
  slug: aicharged-io-scopes
  summary_line: 26 scopes · authorizationCode
score:
  band: strong
  composite: 61.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.9
      facet: regulatory
      mean: 17.9
      score: 43.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 55.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.24
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 43.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: aicharged.io Authentication
  slug: aicharged-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: aicharged.io Domain Security
  slug: aicharged-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: aicharged.io Vulnerability Disclosure
  slug: aicharged-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: aicharged-io-run-a-tool
  slug: aicharged-io-run-a-tool
  url: https://artifacts.apis.io/aicharged-io/skills/aicharged-io-run-a-tool.md
- name: aicharged-io-self-register
  slug: aicharged-io-self-register
  url: https://artifacts.apis.io/aicharged-io/skills/aicharged-io-self-register.md
- name: aicharged-io-steer-a-task
  slug: aicharged-io-steer-a-task
  url: https://artifacts.apis.io/aicharged-io/skills/aicharged-io-steer-a-task.md
slug: aicharged-io
tags:
- Company
- AI Agents
- MCP
- Image Generation
- Video
- Audio
- 3D
- Data
- Developer Tools
- CLI
website: https://aicharged.io/
---
