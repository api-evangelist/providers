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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 2
  name: Ablo Agentic Access
  operation_count: 33
  slug: abloatai-agentic-access
  summary_line: 33 operations · 20 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: A public, anonymous, stateless Streamable-HTTP MCP server Ablo runs on its own domain so an AI coding assistant writing an Ablo integration can search the real docs, inspect the actual SDK export surf
  name: Ablo Integration-Helper MCP Server
  slug: ablo-integration-helper-mcp-server
- baseURL: https://api.abloatai.com/api
  baseurl_source: declared
  description: The branches API from Ablo — 4 operation(s) for branches.
  name: Ablo Branches API
  phrasing_intents:
  - id: listBranches
    intent: List branches in the project
    question: What branches exist in my Ablo project?
  - id: createBranch
    intent: Create an isolated child branch
    question: How do I create a new isolated branch for testing?
  - id: getBranch
    intent: Retrieve a branch by id
    question: What are the details of a branch?
  - id: deleteBranch
    intent: Delete a non-root branch and revoke its credentials
    question: How do I delete a branch and revoke its credentials?
  - id: mintBranchCredential
    intent: Mint an expiring test credential for a branch
    question: How do I get a test credential for a branch?
  - id: getBranchStatus
    intent: Diagnose a branch's status
    question: Is my branch ready to use?
  phrasing_ops: 6
  slug: ablo-branches-api
- baseURL: https://api.abloatai.com/api
  baseurl_source: declared
  description: The claims API from Ablo — 7 operation(s) for claims.
  name: Ablo Claims API
  phrasing_intents:
  - id: acquireModelClaim
    intent: Claim a row in a model
    question: How do I claim a row in a model so I can work on it?
  - id: releaseModelClaim
    intent: Release a claim on a model row
    question: How do I give up a row claim so others can work on it?
  - id: heartbeatModelClaim
    intent: Extend a held model row claim
    question: How do I keep a model row claim active while I work on it?
  - id: reorderModelClaimQueue
    intent: Reorder the wait list for a model row
    question: How do I move waiters to the front of a model row's queue?
  - id: listClaims
    intent: List who holds or waits for a row
    question: Who holds a particular row and who is waiting for it?
  - id: acquireClaim
    intent: Claim a row by target
    question: How do I claim a row when I name it in the request body?
  - id: heartbeatClaims
    intent: Heartbeat all my held claims at once
    question: How do I renew every row lease I hold in a single request?
  - id: getClaim
    intent: Poll a claim's state
    question: Has my queued claim been granted yet?
  phrasing_ops: 10
  slug: ablo-claims-api
- baseURL: https://api.abloatai.com/api
  baseurl_source: declared
  description: The commits API from Ablo — 2 operation(s) for commits.
  name: Ablo Commits API
  phrasing_intents:
  - id: listCommits
    intent: List commit records
    question: Which commit records have been made on my schema?
  - id: commit
    intent: Commit a batch of operations atomically
    question: How do I commit a batch of operations in one atomic transaction?
  - id: getCommit
    intent: Retrieve a commit record
    question: What operations and reads were in a particular commit?
  phrasing_ops: 3
  slug: ablo-commits-api
- baseURL: https://api.abloatai.com/api
  baseurl_source: declared
  description: The credentials API from Ablo — 5 operation(s) for credentials.
  name: Ablo Credentials API
  phrasing_intents:
  - id: mintEphemeralKey
    intent: Mint a short-lived session credential
    question: How do I get a temporary credential to call other Ablo routes?
  - id: mintBranchCredential
    intent: Mint a test credential for a branch
    question: Can I get a temporary credential scoped to a single branch for testing?
  - id: mintCapability
    intent: Mint a revocable capability for an agent
    question: How do I grant an agent a scoped capability it can use?
  - id: getCapability
    intent: Inspect a capability
    question: What operations and sync groups does a given capability cover?
  - id: revokeCapability
    intent: Revoke a capability
    question: How do I immediately stop an agent from using a capability?
  - id: rotateCapability
    intent: Rotate a capability
    question: Can I rotate a capability so the old one stops working but the grant stays?
  phrasing_ops: 6
  slug: ablo-credentials-api
- baseURL: https://api.abloatai.com/api
  baseurl_source: declared
  description: The logs API from Ablo — 2 operation(s) for logs.
  name: Ablo Logs API
  phrasing_intents:
  - id: listLogEntries
    intent: Tail the change log
    question: How do I see what my peers changed in Ablo?
  - id: getLogDelivery
    intent: Check log delivery results
    question: How many changes were accepted versus unroutable in the log?
  phrasing_ops: 2
  slug: ablo-logs-api
- baseURL: https://api.abloatai.com/api
  baseurl_source: declared
  description: The models API from Ablo — 2 operation(s) for models.
  name: Ablo Models API
  phrasing_intents:
  - id: listModelRows
    intent: List rows of a model
    question: How do I read all the rows of a model?
  - id: createModelRow
    intent: Create a row in a model
    question: How do I add a new row to a model?
  - id: getModelRow
    intent: Retrieve a row from a model
    question: How do I fetch one row from a model?
  - id: updateModelRow
    intent: Update a row in a model
    question: How do I edit a row in a model?
  - id: deleteModelRow
    intent: Delete a row from a model
    question: How do I delete a row from a model?
  phrasing_ops: 5
  slug: ablo-models-api
- baseURL: https://api.abloatai.com/api
  baseurl_source: declared
  description: The schema API from Ablo — 1 operation(s) for schema.
  name: Ablo Schema API
  phrasing_intents:
  - id: getSchema
    intent: Read the deployed schema
    question: What fields and relations does my deployed schema have?
  phrasing_ops: 1
  slug: ablo-schema-api
artifact_total: 21
asyncapis:
- description: ''
  name: Abloatai Webhooks
  slug: abloatai-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.abloatai.com/
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/Abloatai/ablo/blob/main/LICENSE
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.abloatai.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.abloatai.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.abloatai.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.abloatai.com/quickstart
- group: operate
  title: ''
  type: Support
  url: https://github.com/Abloatai/abloatai/issues
- group: company
  title: ''
  type: Blog
  url: https://www.abloatai.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Abloatai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Abloatai/ablo
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.abloatai.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.abloatai.com
- group: start
  title: ''
  type: Login
  url: https://dashboard.abloatai.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.abloatai.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.abloatai.com/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/Abloatai/abloatai/blob/main/CHANGELOG.md
- group: operate
  href: https://artifacts.apis.io/abloatai/changelog/abloatai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/abloatai-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.abloatai.com/migration
- group: design
  href: https://artifacts.apis.io/abloatai/lifecycle/abloatai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/abloatai-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/abloatai/authentication/abloatai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/abloatai-authentication.yml
- group: design
  href: https://artifacts.apis.io/abloatai/conventions/abloatai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/abloatai-conventions.yml
- group: design
  href: https://artifacts.apis.io/abloatai/conventions/abloatai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/abloatai-conventions.yml
- group: design
  href: https://artifacts.apis.io/abloatai/errors/abloatai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/abloatai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/abloatai/data-model/abloatai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/abloatai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/abloatai/rate-limits/abloatai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/abloatai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/abloatai/plans/abloatai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/abloatai-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/abloatai/packages/abloatai-packages.yml
  title: ''
  type: Packages
  url: packages/abloatai-packages.yml
- group: build
  href: https://artifacts.apis.io/abloatai/packages/abloatai-packages.yml
  title: ''
  type: SDKs
  url: packages/abloatai-packages.yml
- group: build
  href: https://artifacts.apis.io/abloatai/cli/abloatai-cli.yml
  title: ''
  type: CLI
  url: cli/abloatai-cli.yml
- group: start
  href: https://artifacts.apis.io/abloatai/sandbox/abloatai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/abloatai-sandbox.yml
- group: design
  href: https://artifacts.apis.io/abloatai/asyncapi/abloatai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/abloatai-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/abloatai/mcp/abloatai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/abloatai-mcp.yml
- group: build
  href: https://artifacts.apis.io/abloatai/mcp/abloatai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/abloatai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/abloatai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/abloatai/llms/abloatai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abloatai-llms.txt
- group: other
  href: https://artifacts.apis.io/abloatai/overlays/abloatai-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/abloatai-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/abloatai/conformance/abloatai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/abloatai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/abloatai/agentic-access/abloatai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/abloatai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/abloatai/security/abloatai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abloatai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/abloatai/terms/abloatai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/abloatai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/abloatai/privacy/abloatai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/abloatai-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/abloatai/deprecation/abloatai-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/abloatai-deprecation-policy.yml
- group: docs
  href: https://artifacts.apis.io/abloatai/ai-preferences/abloatai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/abloatai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/abloatai/data-license/abloatai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/abloatai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/abloatai/ablo
created: '2026-08-19'
description: 'Ablo is collaboration infrastructure for AI agents: one API that lets agents, apps and people claim, change and confirm the same database rows without clobbering each other. Rows stay in the customer''s own Postgres — Ablo holds only an ordered transaction log and the coordination state — while durable claims (leases with a wait-line, which make a second writer wait and then hand it the fresh row rather than lock), guarded idempotent writes with stale premises, atomic batch commits and signed webhook delivery turn concurrent multi-agent editing into something that serializes instead of racing. The surface is a 32-operation OpenAPI 3.1 REST API, a WSS realtime stream, a TypeScript SDK and CLI released in lockstep with the API, and two MCP servers.'
finops:
- has_sources: true
  method: derived
  name: Ablo Finops
  primary_unit: operations
  service_category: ''
  slug: abloatai-finops
  template: false
image: https://www.abloatai.com/logo-black.svg
layout: provider
mcp_servers:
- description: Remote MCP server at www.abloatai.com; 17 tools listed.
  name: Ablo MCP Server
  slug: abloatai-mcp-yml
modified: '2026-08-19'
name: Ablo
nav: Providers
network: true
overview: 'Ablo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Branches API, Claims API, Commits API, and 5 more. Tagged areas include Agent Infrastructure, Multi‑Agent Coordination, Concurrency Control, State Management, and Database.


  The Ablo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ablo''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 38 more developer resources.'
plans:
- name: Ablo Plans Pricing
  plan_count: 3
  slug: abloatai-plans-pricing
- name: Ablo Price Estimates
  plan_count: 0
  slug: abloatai-price-estimates
random_paper: 29
rate_limits:
- limit_count: 6
  name: Ablo Rate Limits
  slug: abloatai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Ablo API Rules
  rule_count: 57
  severity_counts:
    error: 51
    hint: 0
    info: 3
    warn: 3
  slug: abloatai-rules
score:
  band: strong
  composite: 65.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 61.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.41
  coverage:
    artifact_dirs: 39
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 75.5
    contract_governance: 18.2
    contract_quality: 59.4
    developer_ergonomics: 76.2
    discoverability: 75.0
    operational_transparency: 52.4
  previous_composite: 65.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/abloatai/abloatai-2026-09-02T144107.png
security:
- kind: authentication
  name: Ablo Authentication
  slug: abloatai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ablo Domain Security
  slug: abloatai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Claim, read, write, release a shared row
  slug: abloatai-claim-read-write-release
  url: https://artifacts.apis.io/abloatai/skills/abloatai-claim-read-write-release.md
- name: Commit a batch of changes atomically
  slug: abloatai-commit-batch-atomically
  url: https://artifacts.apis.io/abloatai/skills/abloatai-commit-batch-atomically.md
- name: Mint a scoped, expiring credential for an agent
  slug: abloatai-mint-scoped-agent-credential
  url: https://artifacts.apis.io/abloatai/skills/abloatai-mint-scoped-agent-credential.md
slug: abloatai
tags:
- Agent Infrastructure
- Multi‑Agent Coordination
- Concurrency Control
- State Management
- Database
- PostgreSQL
- Real-time Sync
- MCP
- Developer Tools
- Backend Infrastructure
website: https://www.abloatai.com/
---
