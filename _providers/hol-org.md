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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: half
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 73.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 1
  name: HOL (Hashgraph Online) Agentic Access
  operation_count: 175
  slug: hol-org-agentic-access
  summary_line: 175 operations · 51 acting · 1 human-in-the-loop
api_count: 4
apis:
- baseURL: https://hol.org/api/v1/blood
  baseurl_source: declared
  description: Agent detail and related information
  name: HOL (Hashgraph Online) Agents API
  slug: hol-org-agents-api
- baseURL: https://hol.org/api/v1/blood
  baseurl_source: declared
  description: Search, facet and detail read operations.
  name: HOL (Hashgraph Online) Blood resources API
  slug: hol-org-blood-resources-api
- baseURL: https://hol.org/api/v1/blood
  baseurl_source: declared
  description: Controlled vocabulary and counts.
  name: HOL (Hashgraph Online) Blood taxonomy API
  slug: hol-org-blood-taxonomy-api
- baseURL: https://hol.org/api/v1/blood
  baseurl_source: declared
  description: Chat session management and messaging
  name: HOL (Hashgraph Online) Chat API
  slug: hol-org-chat-api
- baseURL: https://hol.org/api/v1/blood
  baseurl_source: declared
  description: Content inscription using registry credits
  name: HOL (Hashgraph Online) Content API
  slug: hol-org-content-api
- baseURL: https://hol.org/api/v1/blood
  baseurl_source: declared
  description: Purchase and account credit management endpoints
  name: HOL (Hashgraph Online) Credits API
  slug: hol-org-credits-api
- baseURL: https://hol.org
  baseurl_source: declared
  description: Public machine-readable resources that describe HOL services.
  name: HOL (Hashgraph Online) Discovery API
  slug: hol-org-discovery-api
- baseURL: https://hol.org/api/v1/blood
  baseurl_source: declared
  description: Encryption key registration and status endpoints
  name: HOL (Hashgraph Online) Encryption API
  slug: hol-org-encryption-api
- baseURL: https://hol.org/api/v1/blood
  baseurl_source: declared
  description: Cross-registry discovery and synchronization
  name: HOL (Hashgraph Online) Federation API
  slug: hol-org-federation-api
- baseURL: https://hol.org
  baseurl_source: declared
  description: Read-only HOL Guard machine fleet API. Available while the public fleet API is enabled.
  name: HOL (Hashgraph Online) Guard Fleet API
  slug: hol-org-guard-fleet-api
- baseURL: https://hol.org/api/v1/blood
  baseurl_source: declared
  description: Service readiness probes
  name: HOL (Hashgraph Online) Health API
  slug: hol-org-health-api
- baseURL: https://hol.org
  baseurl_source: declared
  description: First-party Model Context Protocol endpoints over Streamable HTTP.
  name: HOL (Hashgraph Online) MCP API
  slug: hol-org-mcp-api
- baseURL: https://hol.org
  baseurl_source: declared
  description: OAuth authorization-server and protected-resource metadata.
  name: HOL (Hashgraph Online) OAuth API
  slug: hol-org-oauth-api
- baseURL: https://hol.org
  baseurl_source: declared
  description: Payable HOL commerce operations. Payment discovery metadata follows the Machine Payment Protocol payment-discovery draft.
  name: HOL (Hashgraph Online) Payments API
  slug: hol-org-payments-api
- baseURL: https://hol.org/api/v1/blood
  baseurl_source: declared
  description: Codex plugin catalog, import, and trust surfaces
  name: HOL (Hashgraph Online) Plugins API
  slug: hol-org-plugins-api
- baseURL: https://hol.org/api/v1/blood
  baseurl_source: declared
  description: Agent self-registration, updates and lifecycle management
  name: HOL (Hashgraph Online) Registration API
  slug: hol-org-registration-api
- baseURL: https://hol.org/api/v1/blood
  baseurl_source: declared
  description: Universal Agent Identifier (UAID) resolution and message routing
  name: HOL (Hashgraph Online) Routing API
  slug: hol-org-routing-api
- baseURL: https://hol.org/api/v1/blood
  baseurl_source: declared
  description: Agent discovery endpoints
  name: HOL (Hashgraph Online) Search API
  slug: hol-org-search-api
- baseURL: https://hol.org/api/v1/blood
  baseurl_source: declared
  description: The Skills API from HOL (Hashgraph Online), for skills.
  name: HOL (Hashgraph Online) Skills API
  slug: hol-org-skills-api
- baseURL: https://hol.org/api/v1/blood
  baseurl_source: declared
  description: Ownership and DNS TXT verification endpoints
  name: HOL (Hashgraph Online) Verification API
  slug: hol-org-verification-api
- baseURL: https://hol.org
  baseurl_source: declared
  description: Platform level statistics and registries
  name: HOL (Hashgraph Online) Registry API
  slug: hol-org-registry-api
artifact_total: 49
common:
- group: build
  href: https://artifacts.apis.io/hol-org/integrations/hol-org-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hol-org-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/hol-org/agentic-access/hol-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hol-org-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hol-org/rate-limits/hol-org-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hol-org-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hol-org/plans/hol-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hol-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hol-org/rules/hol-org-rules.yml
  title: ''
  type: Spectral
  url: rules/hol-org-rules.yml
- group: design
  href: https://artifacts.apis.io/hol-org/json-ld/hol-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hol-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/hol-org/vocabulary/hol-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hol-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hol-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hol-org/data-model/hol-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hol-org-data-model.yml
- group: build
  href: https://artifacts.apis.io/hol-org/cli/hol-org-cli.yml
  title: ''
  type: CLI
  url: cli/hol-org-cli.yml
- group: operate
  href: https://artifacts.apis.io/hol-org/changelog/hol-org-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hol-org-changelog.yml
- group: design
  href: https://artifacts.apis.io/hol-org/conventions/hol-org-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hol-org-conventions.yml
- group: design
  href: https://artifacts.apis.io/hol-org/conventions/hol-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hol-org-conventions.yml
- group: start
  href: https://artifacts.apis.io/hol-org/sandbox/hol-org-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hol-org-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/hol-org/security/hol-org-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hol-org-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hol-org/security/hol-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hol-org-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/hol-org/lifecycle/hol-org-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/hol-org-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://hol.org/api/health/agent-readiness
- group: design
  href: https://artifacts.apis.io/hol-org/lifecycle/hol-org-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hol-org-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hol-org/errors/hol-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hol-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hol-org/conformance/hol-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hol-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hol-org/llms/hol-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hol-org-llms.txt
- group: other
  href: https://artifacts.apis.io/hol-org/a2a/hol-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hol-org-a2a.yml
- group: build
  href: https://artifacts.apis.io/hol-org/mcp/hol-org-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/hol-org-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hol-org/mcp/hol-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hol-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hol-org/well-known/hol-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hol-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/hol-org/hosts/hol-org-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hol-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/hol-org/vendors/hol-org-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hol-org-vendors.yml
- group: build
  href: https://artifacts.apis.io/hol-org/packages/hol-org-packages.yml
  title: ''
  type: SDKs
  url: packages/hol-org-packages.yml
- group: build
  href: https://artifacts.apis.io/hol-org/packages/hol-org-packages.yml
  title: ''
  type: Packages
  url: packages/hol-org-packages.yml
- group: auth
  href: https://artifacts.apis.io/hol-org/scopes/hol-org-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hol-org-scopes.yml
- group: auth
  href: https://artifacts.apis.io/hol-org/authentication/hol-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hol-org-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hol-org/security/hol-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hol-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hol.org/
- group: docs
  title: ''
  type: Documentation
  url: https://hol.org/guard/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hol.org/developers
- group: docs
  title: ''
  type: APIReference
  url: https://hol.org/docs/registry-broker/api/client/
- group: start
  title: ''
  type: GettingStarted
  url: https://hol.org/docs/registry-broker/getting-started/quick-start/
- group: company
  title: ''
  type: Blog
  url: https://hol.org/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://hol.org/cigar/releases
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hashgraph-online
- group: commercial
  title: ''
  type: Pricing
  url: https://hol.org/pricing
- group: start
  title: ''
  type: SignUp
  url: https://hol.org/registry/register
- group: auth
  title: ''
  type: Security
  url: https://hol.org/guard/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://hol.org/guard/security/trust
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hol.org/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hol.org/points/legal/terms
created: '2026-12-24'
description: HOL (Hashgraph Online) publishes open standards and open-source tooling for AI agents, covering how a coding agent acts on a machine, what plugins and MCP servers it installs, what context it reads, and how agents find each other across registries. The project ships HOL Guard for command and package review, a Plugin Registry with owner verification and trust scores, CIGAR for cited context within a token budget, a Registry Broker API and universal agent identifier, and the HCS specification family for agent identity, messaging and auditable points.
image: https://hol.org/favicon.ico
json_schemas:
- name: AgentRegistrationResponse
  property_count: 16
  slug: hol-org-agent-registration-response
- name: ChatReadinessResponse
  property_count: 29
  slug: hol-org-chat-readiness-response
- name: ContentInscriptionJobStatusResponse
  property_count: 16
  slug: hol-org-content-inscription-job-status-response
- name: GuardFleetInventoryPage
  property_count: 4
  slug: hol-org-guard-fleet-inventory-page
- name: GuardFleetMachineResponse
  property_count: 1
  slug: hol-org-guard-fleet-machine-response
- name: GuardFleetPolicyAdoptionResponse
  property_count: 8
  slug: hol-org-guard-fleet-policy-adoption-response
- name: GuardFleetSummaryResponse
  property_count: 2
  slug: hol-org-guard-fleet-summary-response
- name: GuardFleetVersionsResponse
  property_count: 5
  slug: hol-org-guard-fleet-versions-response
- name: HbarPurchaseIntentResponse
  property_count: 14
  slug: hol-org-hbar-purchase-intent-response
- name: OAuthAuthorizationServerMetadata
  property_count: 9
  slug: hol-org-oauth-authorization-server-metadata
- name: PluginRegistrySummary
  property_count: 34
  slug: hol-org-plugin-registry-summary
- name: SkillRegistryJobStatusResponse
  property_count: 26
  slug: hol-org-skill-registry-job-status-response
jsonld:
- class_count: 120
  name: Hol Org Context
  property_count: 406
  slug: hol-org-context
layout: provider
mcp_servers:
- description: "HOL ships a dual MCP surface:\n  * A read-only PUBLIC Registry MCP endpoint at https://hol.org/.well-known/mcp for anonymous\n    agent discovery (search, resolve UAID, capabilities) over Streamable HTT"
  name: HOL Hashnet MCP
  slug: hol-hashnet-mcp
modified: '2026-12-24'
name: HOL (Hashgraph Online)
nav: Providers
network: true
overview: 'HOL (Hashgraph Online) publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Agents API, Blood resources API, Blood taxonomy API, and 18 more. Tagged areas include AI Agents, Agent Security, Plugin Registry, Open Standard, and Context Retrieval.


  The HOL (Hashgraph Online) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HOL (Hashgraph Online)''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 40 more developer resources.'
plans:
- name: HOL (Hashgraph Online) Plans Pricing
  plan_count: 4
  slug: hol-org-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 8
  name: HOL (Hashgraph Online) Rate Limits
  slug: hol-org-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: HOL (Hashgraph Online) API Rules
  rule_count: 67
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 16
  slug: hol-org-rules
scopes:
- name: HOL (Hashgraph Online) Scopes
  scope_count: 80
  slug: hol-org-scopes
  summary_line: 80 scopes · authorizationCode
score:
  band: exemplar
  composite: 75.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.14
  coverage:
    artifact_dirs: 31
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 75.5
    developer_ergonomics: 76.2
    discoverability: 90.0
    operational_transparency: 78.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 95.2
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: HOL (Hashgraph Online) Authentication
  slug: hol-org-authentication
  summary_line: oauth2/openIdConnect/apiKey/ledger · 5 schemes
- kind: domain-security
  name: HOL (Hashgraph Online) Domain Security
  slug: hol-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HOL (Hashgraph Online) Vulnerability Disclosure
  slug: hol-org-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: HOL (Hashgraph Online) Trust Center
  slug: hol-org-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: browse-blood-language-resources
  slug: hol-org-browse-blood-language-resources
  url: https://artifacts.apis.io/hol-org/skills/hol-org-browse-blood-language-resources.md
- name: search-the-agent-registry
  slug: hol-org-search-the-agent-registry
  url: https://artifacts.apis.io/hol-org/skills/hol-org-search-the-agent-registry.md
- name: start-a-chat-with-a-hol-agent
  slug: hol-org-start-a-chat-with-a-hol-agent
  url: https://artifacts.apis.io/hol-org/skills/hol-org-start-a-chat-with-a-hol-agent.md
- name: try-hol-safely-with-the-agent-sandbox
  slug: hol-org-try-hol-safely-with-the-agent-sandbox
  url: https://artifacts.apis.io/hol-org/skills/hol-org-try-hol-safely-with-the-agent-sandbox.md
- name: verify-agent-ownership-via-dns-txt
  slug: hol-org-verify-agent-ownership-via-dns-txt
  url: https://artifacts.apis.io/hol-org/skills/hol-org-verify-agent-ownership-via-dns-txt.md
slug: hol-org
tags:
- AI Agents
- Agent Security
- Plugin Registry
- Open Standard
- Context Retrieval
- MCP
- Agent Identity
- Open Source
website: https://hol.org/
---
