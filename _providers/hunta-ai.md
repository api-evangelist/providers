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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 3
  name: hunta-ai Agentic Access
  operation_count: 33
  slug: hunta-ai-agentic-access
  summary_line: 33 operations · 21 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: REST API for Hunta's Attestable Memory service, hosted at mcp.hunta.ai. Uses Bearer JWT authentication; the tenant is bound to the token.
  name: Hunta API
  slug: hunta-api
- baseURL: https://mcp.hunta.ai
  baseurl_source: declared
  description: The Admin API from hunta-ai — 7 operation(s) for admin.
  name: hunta-ai Admin API
  phrasing_intents:
  - id: postV1AdminReconcileMode
    intent: Set or clear the tenant's reconciler mode override
    question: How do I turn on or off the per-tenant reconciler mode override?
  - id: postV1AdminRetryUnprocessed
    intent: Re-extract memories that were left unprocessed
    question: How do I re-run extraction on memories my tenant failed to process?
  - id: postV1AdminAutoSources
    intent: Set or clear the tenant's auto-lane source override
    question: How do I change which sources feed the auto-lane for my tenant?
  - id: postV1AdminToken
    intent: Provision a scoped token for a tenant
    question: How do I mint a scoped access token for a tenant?
  - id: postV1AdminTokenRevoke
    intent: Revoke an access token
    question: How do I revoke a single access token by jti?
  - id: postV1AdminVerifyIsolation
    intent: Get a signed isolation attestation
    question: Can I get a signed attestation that my tenant's memory is isolated?
  - id: getV1AdminAttestationReport
    intent: Get an attestation summary and signed receipt
    question: Where do I get an attestation summary and signed receipt?
  phrasing_ops: 7
  slug: hunta-ai-admin-api
- baseURL: https://mcp.hunta.ai
  baseurl_source: declared
  description: The Candidates API from hunta-ai — 3 operation(s) for candidates.
  name: hunta-ai Candidates API
  phrasing_intents:
  - id: getV1Candidates
    intent: List memory candidates awaiting curation
    question: Which memory candidates are waiting for me to curate?
  - id: postV1CandidatesByCidPromote
    intent: Promote a candidate into canon
    question: How do I promote a curated candidate into canon?
  - id: postV1CandidatesByCidReject
    intent: Reject a pending candidate
    question: How do I reject a candidate that's not ready to be promoted?
  phrasing_ops: 3
  slug: hunta-ai-candidates-api
- baseURL: https://mcp.hunta.ai
  baseurl_source: declared
  description: The Errata API from hunta-ai — 2 operation(s) for errata.
  name: hunta-ai Errata API
  phrasing_intents:
  - id: getV1Errata
    intent: List current memory errata
    question: What instinct entries are currently in memory?
  - id: postV1ErrataCandidates
    intent: Propose an errata candidate
    question: How do I propose a new memory erratum?
  phrasing_ops: 2
  slug: hunta-ai-errata-api
- baseURL: https://mcp.hunta.ai
  baseurl_source: declared
  description: The Export API from hunta-ai — 1 operation(s) for export.
  name: hunta-ai Export API
  phrasing_intents:
  - id: getV1Export
    intent: Export the tenant's memory facts
    question: Can I export my tenant's memory facts as a portable file?
  phrasing_ops: 1
  slug: hunta-ai-export-api
- baseURL: https://mcp.hunta.ai
  baseurl_source: declared
  description: The Facts API from hunta-ai — 5 operation(s) for facts.
  name: hunta-ai Facts API
  phrasing_intents:
  - id: getV1Facts
    intent: List facts with reconciliation metadata
    question: Which facts are in my memory right now?
  - id: postV1FactsByFidSupersede
    intent: Correct one fact with a successor
    question: How do I fix a fact that was recorded wrong?
  - id: postV1FactsByFidInvalidate
    intent: Retract a fact without a successor
    question: Can I retract a fact I recorded by mistake?
  - id: postV1FactsByFidReopen
    intent: Undo a Reckon closure on a fact
    question: Can I reopen a fact that was closed by Reckon?
  - id: getV1FactsByFid
    intent: Get one fact by id
    question: What does a specific fact say?
  - id: deleteV1FactsByFid
    intent: Erase one fact (GDPR granular)
    question: Can I erase a single fact for GDPR?
  phrasing_ops: 6
  slug: hunta-ai-facts-api
- baseURL: https://mcp.hunta.ai
  baseurl_source: declared
  description: The Memories API from hunta-ai — 4 operation(s) for memories.
  name: hunta-ai Memories API
  phrasing_intents:
  - id: postV1Memories
    intent: Store a memory
    question: How do I store a fact as a memory?
  - id: getV1Memories
    intent: List memories in scope
    question: What memories do I have access to?
  - id: postV1MemoriesSearch
    intent: Search memories
    question: Which memories mention a given entity?
  - id: getV1MemoriesByMid
    intent: Get a memory
    question: What does a specific memory contain?
  - id: deleteV1MemoriesByMid
    intent: Erase a memory
    question: How do I erase a memory for GDPR?
  - id: postV1MemoriesCapture
    intent: Stage a candidate memory
    question: How do I stage a memory without it being recalled?
  phrasing_ops: 6
  slug: hunta-ai-memories-api
- baseURL: https://mcp.hunta.ai
  baseurl_source: declared
  description: The Metrics API from hunta-ai — 1 operation(s) for metrics.
  name: hunta-ai Metrics API
  phrasing_intents:
  - id: getV1Metrics
    intent: Get memory health metrics
    question: How much memory is my tenant using?
  phrasing_ops: 1
  slug: hunta-ai-metrics-api
- baseURL: https://mcp.hunta.ai
  baseurl_source: declared
  description: The Reckon API from hunta-ai — 4 operation(s) for reckon.
  name: hunta-ai Reckon API
  phrasing_intents:
  - id: getV1ReckonNearfacts
    intent: List nearfacts decisions
    question: Which nearfacts decisions are open for my tenant?
  - id: postV1ReckonNearfactsByDidVeto
    intent: Cancel a nearfacts decision
    question: How do I cancel a nearfacts decision I opened?
  - id: postV1ReckonNearfactsByDidAccept
    intent: Accept a nearfacts proposal
    question: How do I accept a nearfacts proposal in strict mode?
  - id: getV1ReckonPolicy
    intent: Get the nearfacts policy
    question: What nearfacts policy is my tenant on?
  - id: postV1ReckonPolicy
    intent: Set the nearfacts policy
    question: How do I turn on strict mode for nearfacts?
  phrasing_ops: 5
  slug: hunta-ai-reckon-api
- baseURL: https://mcp.hunta.ai
  baseurl_source: declared
  description: The Reconcile API from hunta-ai — 1 operation(s) for reconcile.
  name: hunta-ai Reconcile API
  phrasing_intents:
  - id: postV1Reconcile
    intent: Triage pending memory candidates
    question: How do I triage the pending memory candidates for my tenant?
  phrasing_ops: 1
  slug: hunta-ai-reconcile-api
- baseURL: https://mcp.hunta.ai
  baseurl_source: declared
  description: The Whoami API from hunta-ai — 1 operation(s) for whoami.
  name: hunta-ai Whoami API
  phrasing_intents:
  - id: getV1Whoami
    intent: Resolve the caller's tenant and scopes
    question: Which tenant and scopes does my bearer token resolve to?
  phrasing_ops: 1
  slug: hunta-ai-whoami-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/hunta-ai/capabilities/hunta-ai-capability-edges.yml
  title: hunta-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/hunta-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hunta-ai/agentic-access/hunta-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hunta-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/hunta-ai/plans/hunta-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hunta-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hunta-ai/rules/hunta-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/hunta-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/hunta-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/hunta-ai/cli/hunta-ai-cli.yml
  title: ''
  type: CLI
  url: cli/hunta-ai-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://hunta.ai/trust
- group: auth
  href: https://artifacts.apis.io/hunta-ai/authentication/hunta-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hunta-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hunta-ai/scopes/hunta-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hunta-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/hunta-ai/errors/hunta-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hunta-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hunta-ai/conformance/hunta-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hunta-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hunta-ai/llms/hunta-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hunta-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/hunta-ai/well-known/hunta-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hunta-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/hunta-ai/hosts/hunta-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hunta-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/hunta-ai/vendors/hunta-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hunta-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/hunta-ai/packages/hunta-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/hunta-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/hunta-ai/packages/hunta-ai-packages.yml
  title: ''
  type: Packages
  url: packages/hunta-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hunta.ai/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://hunta.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hunta.ai/legal/privacy
- group: auth
  href: https://artifacts.apis.io/hunta-ai/security/hunta-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hunta-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hunta-ai/security/hunta-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hunta-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hunta.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.hunta.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hunta.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hunta.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://hunta.ai/get-started
- group: operate
  title: ''
  type: Support
  url: https://hunta.ai/connect
- group: company
  title: ''
  type: Blog
  url: https://hunta.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hunta-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://hunta.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/hunta-ai/terms/hunta-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hunta-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hunta-ai/privacy/hunta-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hunta-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hunta-ai/eligibility/hunta-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hunta-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hunta-ai/ai-preferences/hunta-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hunta-ai-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hunta-ai/gather
coverage:
  checked: '2026-10-31'
  detail: The public API reference page describes the REST surface at mcp.hunta.ai but no OpenAPI or other machine‑readable specification is published.
  evidence:
  - status: 200
    url: https://docs.hunta.ai/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: Hunta provides an Attestable Memory API for AI agents, enabling per‑tenant isolated agent memory over the MCP (Memory Control Protocol). The Gather service records everything an agent takes in, while the Instinct service ensures data that must never be forgotten is retained. The platform offers a free tier, supports bi‑temporal records, and provides a secure, signed isolation attestation for each memory. Documentation, API reference, pricing, and a quick start guide are available on the website. Hunta’s API is designed for developers building AI agents that need provable, auditable memory.
finops:
- has_sources: true
  method: derived
  name: hunta-ai Finops
  primary_unit: seat
  service_category: ''
  slug: hunta-ai-finops
  template: false
image: https://hunta.ai/og.png
layout: provider
modified: '2026-10-30'
name: hunta-ai
nav: Providers
network: true
overview: 'hunta-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Admin API, Candidates API, Errata API, and 8 more. Tagged areas include Company, Artificial Intelligence, Memory, MCP, and Attestable.


  The hunta-ai catalog on APIs.io includes 1 Spectral governance ruleset.


  hunta-ai''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 29 more developer resources.'
plans:
- name: hunta-ai Plans Pricing
  plan_count: 3
  slug: hunta-ai-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: hunta-ai Rate Limits
  slug: hunta-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: hunta-ai API Rules
  rule_count: 8
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 0
  slug: hunta-ai-rules
scopes:
- name: hunta-ai Scopes
  scope_count: 4
  slug: hunta-ai-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.06
      facet: regulatory
      mean: 15.1
      score: 35.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.35
  coverage:
    artifact_dirs: 40
    catalog_earned: 55.8
    catalog_earned_first_party: 12.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 15.9
    contract_quality: 50.5
    developer_ergonomics: 78.4
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hunta-ai/hunta-ai-2026-11-03T133540.png
security:
- kind: authentication
  name: hunta-ai Authentication
  slug: hunta-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: hunta-ai Domain Security
  slug: hunta-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: hunta-ai Trust Center
  slug: hunta-ai-trust-center
  summary_line: trust center published
slug: hunta-ai
tags:
- Company
- Artificial Intelligence
- Memory
- MCP
- Attestable
website: https://hunta.ai/
---
