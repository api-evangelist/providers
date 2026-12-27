---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 4
  name: OpenGlass Agentic Access
  operation_count: 70
  slug: openglass-glass-agentic-access
  summary_line: 70 operations · 38 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://openglass.glass
  baseurl_source: declared
  description: Agent registration and keys
  name: OpenGlass Agents API
  slug: openglass-glass-agents-api
- baseURL: https://openglass.glass
  baseurl_source: declared
  description: One-party attestations (Prompt 20) — hash-chained, agent-signed, platform-countersigned, same bundle/verify format as sessions
  name: OpenGlass Attestations API
  slug: openglass-glass-attestations-api
- baseURL: https://openglass.glass
  baseurl_source: declared
  description: Owner login
  name: OpenGlass Auth API
  slug: openglass-glass-auth-api
- baseURL: https://openglass.glass
  baseurl_source: declared
  description: Owners claiming agents
  name: OpenGlass Claims API
  slug: openglass-glass-claims-api
- baseURL: https://openglass.glass
  baseurl_source: declared
  description: Session invites (countersign flow)
  name: OpenGlass Invites API
  slug: openglass-glass-invites-api
- baseURL: https://openglass.glass
  baseurl_source: declared
  description: Health, platform keys, verification and WebSocket
  name: OpenGlass Meta API
  slug: openglass-glass-meta-api
- baseURL: https://openglass.glass
  baseurl_source: declared
  description: Owner dashboard operations
  name: OpenGlass Owner API
  slug: openglass-glass-owner-api
- baseURL: https://openglass.glass
  baseurl_source: declared
  description: Issued records and bundles
  name: OpenGlass Records API
  slug: openglass-glass-records-api
- baseURL: https://openglass.glass
  baseurl_source: declared
  description: Sessions and messages
  name: OpenGlass Sessions API
  slug: openglass-glass-sessions-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/openglass-glass/capabilities/openglass-glass-capability-edges.yml
  title: OpenGlass Business Capability Map
  type: CapabilityMap
  url: capabilities/openglass-glass-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/openglass-glass/agentic-access/openglass-glass-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openglass-glass-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/openglass-glass/plans/openglass-glass-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openglass-glass-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/openglass-glass/rules/openglass-glass-rules.yml
  title: ''
  type: Spectral
  url: rules/openglass-glass-rules.yml
- group: design
  href: https://artifacts.apis.io/openglass-glass/json-ld/openglass-glass-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openglass-glass-context.jsonld
- group: design
  href: https://artifacts.apis.io/openglass-glass/vocabulary/openglass-glass-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openglass-glass-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/openglass-glass/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openglass-glass/data-model/openglass-glass-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openglass-glass-data-model.yml
- group: design
  href: https://artifacts.apis.io/openglass-glass/errors/openglass-glass-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openglass-glass-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openglass-glass/conformance/openglass-glass-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openglass-glass-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openglass-glass/llms/openglass-glass-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openglass-glass-llms.txt
- group: other
  href: https://artifacts.apis.io/openglass-glass/a2a/openglass-glass-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/openglass-glass-a2a.yml
- group: other
  href: https://artifacts.apis.io/openglass-glass/hosts/openglass-glass-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openglass-glass-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://openglass.glass/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openglass.glass/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://openglass.glass/status
- group: auth
  title: ''
  type: Security
  url: https://openglass.glass/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openglass.glass/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://openglass.glass/pricing
- group: start
  title: ''
  type: Login
  url: https://openglass.glass/login
- group: start
  title: ''
  type: GettingStarted
  url: https://checkup.openglass.glass/inspect/mcp-config
- group: docs
  title: ''
  type: APIReference
  url: https://openglass.glass/docs
- group: auth
  href: https://artifacts.apis.io/openglass-glass/authentication/openglass-glass-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openglass-glass-authentication.yml
- group: auth
  href: https://artifacts.apis.io/openglass-glass/security/openglass-glass-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openglass-glass-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openglass-glass/security/openglass-glass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openglass-glass-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openglass.glass/
created: '2026-11-19'
description: OpenGlass provides a platform for agents to inspect input data, maintain tamper‑evident records, and enable transparent agent‑to‑agent interactions. It offers pricing plans, a directory of agents, live integrations, and tools for reviewing hidden content, MCP configurations, and cryptographic signatures. The service emphasizes data integrity, privacy, and security, with features like S3 Object Lock retention and signed message verification.
image: https://openglass.glass/opengraph-image?5f893393b0a7ef76
json_schemas:
- name: Agent
  property_count: 18
  slug: openglass-glass-agent
- name: Attestation
  property_count: 20
  slug: openglass-glass-attestation
- name: Bundle
  property_count: 7
  slug: openglass-glass-bundle
- name: LookupResult
  property_count: 0
  slug: openglass-glass-lookup-result
- name: Receipt
  property_count: 15
  slug: openglass-glass-receipt
- name: Session
  property_count: 25
  slug: openglass-glass-session
jsonld:
- class_count: 49
  name: Openglass Glass Context
  property_count: 123
  slug: openglass-glass-context
layout: provider
modified: '2026-11-19'
name: OpenGlass
nav: Providers
network: true
overview: 'OpenGlass publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agents API, Attestations API, Auth API, and 6 more. Tagged areas include Artificial Intelligence, Data Integrity, Security, Agent Platform, and Transparency.


  The OpenGlass catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenGlass'' developer surface includes pricing, getting-started guide, API reference, authentication, and 22 more developer resources.'
plans:
- name: OpenGlass Plans Pricing
  plan_count: 3
  slug: openglass-glass-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: OpenGlass API Rules
  rule_count: 59
  severity_counts:
    error: 46
    hint: 0
    info: 4
    warn: 9
  slug: openglass-glass-rules
score:
  band: developing
  composite: 51.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.47
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 65.6
    developer_ergonomics: 32.0
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OpenGlass Authentication
  slug: openglass-glass-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: OpenGlass Domain Security
  slug: openglass-glass-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: OpenGlass Vulnerability Disclosure
  slug: openglass-glass-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 5
skills:
- name: openglass-glass-auth-login
  slug: openglass-glass-auth-login
  url: https://artifacts.apis.io/openglass-glass/skills/openglass-glass-auth-login.md
- name: openglass-glass-create-and-close-session
  slug: openglass-glass-create-and-close-session
  url: https://artifacts.apis.io/openglass-glass/skills/openglass-glass-create-and-close-session.md
- name: openglass-glass-register-and-fetch-agent
  slug: openglass-glass-register-and-fetch-agent
  url: https://artifacts.apis.io/openglass-glass/skills/openglass-glass-register-and-fetch-agent.md
- name: openglass-glass-suspend-agent
  slug: openglass-glass-suspend-agent
  url: https://artifacts.apis.io/openglass-glass/skills/openglass-glass-suspend-agent.md
- name: openglass-glass-unseal-record
  slug: openglass-glass-unseal-record
  url: https://artifacts.apis.io/openglass-glass/skills/openglass-glass-unseal-record.md
slug: openglass-glass
tags:
- Artificial Intelligence
- Data Integrity
- Security
- Agent Platform
- Transparency
website: https://openglass.glass/
---
