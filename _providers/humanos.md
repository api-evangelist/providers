---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 1
  name: Humanos Agentic Access
  operation_count: 30
  slug: humanos-agentic-access
  summary_line: 30 operations · 12 acting · 1 human-in-the-loop
api_count: 6
apis:
- description: Remote Model Context Protocol server that connects an AI client to Humanos so every tool call it makes is verified against the organization's policy (OAuth-protected; documented at docs.humanos.tech/e
  name: Humanos MCP Server
  slug: humanos-mcp-server
- baseURL: https://api.humanos.tech
  baseurl_source: declared
  description: The Actions API from Humanos, for actions.
  name: Humanos Actions API
  slug: humanos-actions-api
- baseURL: https://api.humanos.tech
  baseurl_source: declared
  description: The Agents API from Humanos, for agents.
  name: Humanos Agents API
  slug: humanos-agents-api
- baseURL: https://api.humanos.tech
  baseurl_source: declared
  description: The Approval API from Humanos, for approval.
  name: Humanos Approval API
  slug: humanos-approval-api
- baseURL: https://api.humanos.tech
  baseurl_source: declared
  description: The Audit trail API from Humanos, for audit trail.
  name: Humanos Audit trail API
  slug: humanos-audit-trail-api
- baseURL: https://api.humanos.tech
  baseurl_source: declared
  description: The Call proof API from Humanos, for call proof.
  name: Humanos Call proof API
  slug: humanos-call-proof-api
- baseURL: https://api.humanos.tech
  baseurl_source: declared
  description: The Credentials API from Humanos, for credentials.
  name: Humanos Credentials API
  slug: humanos-credentials-api
- baseURL: https://api.humanos.tech
  baseurl_source: declared
  description: The DID API from Humanos, for did.
  name: Humanos DID API
  slug: humanos-did-api
- baseURL: https://api.humanos.tech
  baseurl_source: declared
  description: The Intelligence API from Humanos, for intelligence.
  name: Humanos Intelligence API
  slug: humanos-intelligence-api
- baseURL: https://api.humanos.tech
  baseurl_source: declared
  description: The Requests API from Humanos, for requests.
  name: Humanos Requests API
  slug: humanos-requests-api
- baseURL: https://api.humanos.tech
  baseurl_source: declared
  description: The Resource API from Humanos, for resource.
  name: Humanos Resource API
  slug: humanos-resource-api
- baseURL: https://api.humanos.tech
  baseurl_source: declared
  description: The User API from Humanos, for user.
  name: Humanos User API
  slug: humanos-user-api
- baseURL: https://api.humanos.tech
  baseurl_source: declared
  description: The Webhooks API from Humanos, for webhooks.
  name: Humanos Webhooks API
  slug: humanos-webhooks-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/humanos/agentic-access/humanos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/humanos-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/humanos/rate-limits/humanos-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/humanos-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/humanos/plans/humanos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/humanos-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/humanos/rules/humanos-rules.yml
  title: ''
  type: Spectral
  url: rules/humanos-rules.yml
- group: design
  href: https://artifacts.apis.io/humanos/json-ld/humanos-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/humanos-context.jsonld
- group: design
  href: https://artifacts.apis.io/humanos/vocabulary/humanos-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/humanos-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/humanos/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/humanos/data-model/humanos-data-model.yml
  title: ''
  type: DataModel
  url: data-model/humanos-data-model.yml
- group: design
  href: https://artifacts.apis.io/humanos/components/humanos-components.yml
  title: ''
  type: Components
  url: components/humanos-components.yml
- group: build
  href: https://artifacts.apis.io/humanos/cli/humanos-cli.yml
  title: ''
  type: CLI
  url: cli/humanos-cli.yml
- group: operate
  href: https://artifacts.apis.io/humanos/changelog/humanos-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/humanos-changelog.yml
- group: design
  href: https://artifacts.apis.io/humanos/conventions/humanos-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/humanos-conventions.yml
- group: design
  href: https://artifacts.apis.io/humanos/conventions/humanos-conventions.yml
  title: ''
  type: Conventions
  url: conventions/humanos-conventions.yml
- group: start
  href: https://artifacts.apis.io/humanos/sandbox/humanos-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/humanos-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/humanos/lifecycle/humanos-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/humanos-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/humanos/lifecycle/humanos-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/humanos-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/humanos/errors/humanos-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/humanos-error-codes.yml
- group: design
  href: https://artifacts.apis.io/humanos/errors/humanos-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/humanos-problem-types.yml
- group: design
  href: https://artifacts.apis.io/humanos/conformance/humanos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/humanos-conformance.yml
- group: other
  href: https://artifacts.apis.io/humanos/overlays/humanos-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/humanos-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/humanos/llms/humanos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/humanos-llms.txt
- group: other
  href: https://artifacts.apis.io/humanos/a2a/humanos-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/humanos-a2a.yml
- group: build
  href: https://artifacts.apis.io/humanos/mcp/humanos-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/humanos-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/humanos/mcp/humanos-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/humanos-mcp.yml
- group: auth
  href: https://artifacts.apis.io/humanos/well-known/humanos-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/humanos-app-security.txt
- group: agent
  href: https://artifacts.apis.io/humanos/well-known/humanos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/humanos-well-known.yml
- group: other
  href: https://artifacts.apis.io/humanos/hosts/humanos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/humanos-hosts.yml
- group: build
  href: https://artifacts.apis.io/humanos/integrations/humanos-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/humanos-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/humanos/vendors/humanos-vendors.yml
  title: ''
  type: Vendors
  url: vendors/humanos-vendors.yml
- group: build
  href: https://artifacts.apis.io/humanos/packages/humanos-packages.yml
  title: ''
  type: SDKs
  url: packages/humanos-packages.yml
- group: build
  href: https://artifacts.apis.io/humanos/packages/humanos-packages.yml
  title: ''
  type: Packages
  url: packages/humanos-packages.yml
- group: auth
  href: https://artifacts.apis.io/humanos/authentication/humanos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/humanos-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.humanos.tech/
- group: auth
  href: https://artifacts.apis.io/humanos/security/humanos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humanos-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.humanos.tech/essentials/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.humanos.tech/api-reference/latest/agents/list-agents
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.humanos.tech/essentials/quick-start
- group: auth
  title: ''
  type: Authentication
  url: https://docs.humanos.tech/essentials/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://www.humanos.tech/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.humanos.tech/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://www.humanos.tech/status
- group: start
  title: ''
  type: SignUp
  url: https://app.humanos.tech
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Humanos-App
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/humanosai/
- group: other
  title: ''
  type: X
  url: https://x.com/humanosai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.humanos.tech/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.humanos.tech/legal/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.humanos.tech/llms.txt
created: '2026-12-16'
description: 'Humanos (Humanos Labs, Inc.) is the Risk Network for AI: it helps companies measure, control and transfer AI risk through continuous Risk Intelligence. It gives every AI agent a verified identity and a live risk score updated as the agent acts, enforces deterministic limits, policies and real-time human approvals around agent actions, and turns verified identity, permissions and behavior into risk intelligence that insurers, lenders and partners use to unlock insurance, credit, yield and other financial products. Developers integrate through a REST API, an Agent SDK (TypeScript, Python, .NET), an MCP server and webhooks. Backed by Anthemis.'
image: https://humanos.tech/opengraph-image.png?bdf84919a7de0229
json_schemas:
- name: ChainEntity
  property_count: 9
  slug: humanos-chain-entity
- name: CreateSubjectDto
  property_count: 5
  slug: humanos-create-subject-dto
- name: CredentialEntity
  property_count: 11
  slug: humanos-credential-entity
- name: GenerateRequestDto
  property_count: 10
  slug: humanos-generate-request-dto
- name: PresentationEntity
  property_count: 2
  slug: humanos-presentation-entity
- name: VerifyPresentationDto
  property_count: 3
  slug: humanos-verify-presentation-dto
jsonld:
- class_count: 107
  name: Humanos Context
  property_count: 227
  slug: humanos-context
layout: provider
mcp_servers:
- description: 'Remote Model Context Protocol server from Humanos. An AI client connected to it becomes an agent under the organization''s policy: it registers, declares the tools it can call, reads the policy, and ve'
  name: Humanos MCP Server
  slug: humanos-mcp-server
modified: '2026-12-16'
name: Humanos
nav: Providers
network: true
overview: 'Humanos publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Actions API, Agents API, Approval API, and 10 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Risk Management, and Agent Governance.


  The Humanos catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Humanos'' developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 41 more developer resources.'
plans:
- name: Humanos Plans Pricing
  plan_count: 2
  slug: humanos-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: Humanos Rate Limits
  slug: humanos-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Humanos API Rules
  rule_count: 55
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 9
  slug: humanos-rules
score:
  band: strong
  composite: 63.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 16.6
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.01
  coverage:
    artifact_dirs: 32
    catalog_earned: 81.8
    catalog_earned_first_party: 16.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.3
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 71.9
    developer_ergonomics: 64.5
    discoverability: 80.0
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Humanos Authentication
  slug: humanos-authentication
  summary_line: http/hmac-signature/oauth2 · 3 schemes
- kind: domain-security
  name: Humanos Domain Security
  slug: humanos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: audit-an-agent
  slug: humanos-audit-an-agent
  url: https://artifacts.apis.io/humanos/skills/humanos-audit-an-agent.md
- name: request-human-approval
  slug: humanos-request-human-approval
  url: https://artifacts.apis.io/humanos/skills/humanos-request-human-approval.md
- name: trace-an-audit-trail
  slug: humanos-trace-an-audit-trail
  url: https://artifacts.apis.io/humanos/skills/humanos-trace-an-audit-trail.md
- name: verify-a-credential
  slug: humanos-verify-a-credential
  url: https://artifacts.apis.io/humanos/skills/humanos-verify-a-credential.md
slug: humanos
tags:
- Company
- Artificial Intelligence
- AI Agents
- Risk Management
- Agent Governance
- Insurance
- Fintech
- Verifiable Credentials
website: https://www.humanos.tech/
---
