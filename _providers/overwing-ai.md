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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 5
  name: Overwing Agentic Access
  operation_count: 103
  slug: overwing-ai-agentic-access
  summary_line: 103 operations · 51 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://overwing.ai
  baseurl_source: declared
  description: Keys, usage, webhooks, identity
  name: Overwing Account API
  slug: overwing-ai-account-api
- baseURL: https://overwing.ai
  baseurl_source: declared
  description: 'Overwing Atlas: open data on AI agents. Registry, user-agent lookups, datasets, and reports. Separate product, same API key.'
  name: Overwing Atlas API
  slug: overwing-ai-atlas-api
- baseURL: https://overwing.ai
  baseurl_source: declared
  description: 'Overwing Beacon: is a site reachable by agents? One paid lookup that checks robots.txt, llms.txt, MCP, A2A and OpenAPI and how the home page reads to a model. No key: pay per check.'
  name: Overwing Beacon API
  slug: overwing-ai-beacon-api
- baseURL: https://overwing.ai
  baseurl_source: declared
  description: Plans and subscriptions (Stripe)
  name: Overwing Billing API
  slug: overwing-ai-billing-api
- baseURL: https://overwing.ai
  baseurl_source: declared
  description: 'Overwing CAD: describe a mechanical part, get a parametric model and STEP and STL files. Paid per part over x402.'
  name: Overwing CAD API
  slug: overwing-ai-cad-api
- baseURL: https://overwing.ai
  baseurl_source: declared
  description: Score text against a rule set
  name: Overwing Evaluate API
  slug: overwing-ai-evaluate-api
- baseURL: https://overwing.ai
  baseurl_source: declared
  description: Health and discovery
  name: Overwing Meta API
  slug: overwing-ai-meta-api
- baseURL: https://overwing.ai
  baseurl_source: declared
  description: Self-serve account creation
  name: Overwing Onboarding API
  slug: overwing-ai-onboarding-api
- baseURL: https://overwing.ai
  baseurl_source: declared
  description: 'Overwing Preflight: should an agent sign this Solana transaction? Simulates the unsigned transaction, compares what it would take from the wallet against the caller''s policy, and answers allow or refu'
  name: Overwing Preflight API
  slug: overwing-ai-preflight-api
- baseURL: https://overwing.ai
  baseurl_source: declared
  description: Prebuilt and custom rule sets
  name: Overwing Rule sets API
  slug: overwing-ai-rule-sets-api
- baseURL: https://overwing.ai
  baseurl_source: declared
  description: 'Overwing Tower: clearance for agents operating legacy systems. Typed operations, per-agent keys, policy decisions (auto / review / reject), human review, signed receipts.'
  name: Overwing Tower API
  slug: overwing-ai-tower-api
artifact_total: 31
common:
- group: other
  href: https://artifacts.apis.io/overwing-ai/capabilities/overwing-ai-capability-edges.yml
  title: Overwing Business Capability Map
  type: CapabilityMap
  url: capabilities/overwing-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/overwing-ai/agentic-access/overwing-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/overwing-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/overwing-ai/plans/overwing-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/overwing-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/overwing-ai/rules/overwing-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/overwing-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/overwing-ai/json-ld/overwing-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/overwing-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/overwing-ai/vocabulary/overwing-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/overwing-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/overwing-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/overwing-ai/data-model/overwing-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/overwing-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/overwing-ai/conventions/overwing-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/overwing-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/overwing-ai/conventions/overwing-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/overwing-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/overwing-ai/errors/overwing-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/overwing-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/overwing-ai/conformance/overwing-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/overwing-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/overwing-ai/llms/overwing-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/overwing-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/overwing-ai/a2a/overwing-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/overwing-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/overwing-ai/mcp/overwing-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/overwing-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/overwing-ai/mcp/overwing-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/overwing-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/overwing-ai/well-known/overwing-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/overwing-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/overwing-ai/well-known/overwing-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/overwing-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/overwing-ai/hosts/overwing-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/overwing-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/overwing-ai/vendors/overwing-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/overwing-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://overwing.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://overwing.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://overwing.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://overwing.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://overwing.ai/login
- group: docs
  title: ''
  type: APIReference
  url: https://overwing.ai/docs
- group: auth
  href: https://artifacts.apis.io/overwing-ai/authentication/overwing-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/overwing-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/overwing-ai/security/overwing-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/overwing-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/overwing-ai/security/overwing-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/overwing-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/overwing-ai/security/overwing-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/overwing-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://overwing.ai/
created: '2026-11-20'
description: Overwing provides AI agent‑operated guardrails and decision layers for legacy business systems such as IBM i and SAP. Their Tower product decides whether each write is allowed, needs human review, or is rejected, and signs a receipt for every step. Guardrails check text before an agent sends it, and the platform offers open data on agents (Atlas) and product reachability (Beacon).
image: https://overwing.ai/opengraph-image?975b8b9d97d6aa53
json_schemas:
- name: AtlasAgent
  property_count: 19
  slug: overwing-ai-atlas-agent
- name: BeaconReport
  property_count: 13
  slug: overwing-ai-beacon-report
- name: EvaluateRequest
  property_count: 5
  slug: overwing-ai-evaluate-request
- name: Evaluation
  property_count: 7
  slug: overwing-ai-evaluation
- name: PreflightRequest
  property_count: 2
  slug: overwing-ai-preflight-request
- name: PreflightVerdict
  property_count: 12
  slug: overwing-ai-preflight-verdict
jsonld:
- class_count: 39
  name: Overwing Ai Context
  property_count: 158
  slug: overwing-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at overwing.ai.
  name: Overwing MCP Server
  slug: overwing-ai-mcp-yml
modified: '2026-11-20'
name: Overwing
nav: Providers
network: true
overview: 'Overwing publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, Atlas API, Beacon API, and 8 more. Tagged areas include Artificial Intelligence, Agents, Guardrails, Legacy Systems, and IBM.


  The Overwing catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Overwing''s developer surface includes pricing, API reference, authentication, and 28 more developer resources.'
plans:
- name: Overwing Plans Pricing
  plan_count: 7
  slug: overwing-ai-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Overwing API Rules
  rule_count: 61
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 9
  slug: overwing-ai-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.84
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 20.3
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Overwing Authentication
  slug: overwing-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Overwing Domain Security
  slug: overwing-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Overwing Vulnerability Disclosure
  slug: overwing-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Overwing Trust Center
  slug: overwing-ai-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: overwing-ai-create-and-run-agent-action
  slug: overwing-ai-create-and-run-agent-action
  url: https://artifacts.apis.io/overwing-ai/skills/overwing-ai-create-and-run-agent-action.md
- name: overwing-ai-manage-api-keys
  slug: overwing-ai-manage-api-keys
  url: https://artifacts.apis.io/overwing-ai/skills/overwing-ai-manage-api-keys.md
- name: overwing-ai-onboarding
  slug: overwing-ai-onboarding
  url: https://artifacts.apis.io/overwing-ai/skills/overwing-ai-onboarding.md
- name: overwing-ai-register-and-verify-agent
  slug: overwing-ai-register-and-verify-agent
  url: https://artifacts.apis.io/overwing-ai/skills/overwing-ai-register-and-verify-agent.md
- name: overwing-ai-subscribe-plan
  slug: overwing-ai-subscribe-plan
  url: https://artifacts.apis.io/overwing-ai/skills/overwing-ai-subscribe-plan.md
slug: overwing-ai
tags:
- Artificial Intelligence
- Agents
- Guardrails
- Legacy Systems
- IBM
- SAP
website: https://overwing.ai/
---
