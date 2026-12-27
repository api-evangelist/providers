---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Life Scenario Agentic Access
  operation_count: 3
  slug: lifescenario-ai-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://lifescenario.ai
  baseurl_source: declared
  description: The Health API from Life Scenario — 1 operation(s) for health.
  name: Life Scenario Health API
  slug: lifescenario-ai-health-api
- baseURL: https://lifescenario.ai
  baseurl_source: declared
  description: The Mcp API from Life Scenario — 2 operation(s) for mcp.
  name: Life Scenario MCP API
  slug: lifescenario-ai-mcp-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/lifescenario-ai/capabilities/lifescenario-ai-capability-edges.yml
  title: Life Scenario Business Capability Map
  type: CapabilityMap
  url: capabilities/lifescenario-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lifescenario-ai/agentic-access/lifescenario-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lifescenario-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lifescenario-ai/plans/lifescenario-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lifescenario-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lifescenario-ai/rules/lifescenario-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/lifescenario-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/lifescenario-ai/json-ld/lifescenario-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lifescenario-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/lifescenario-ai/vocabulary/lifescenario-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lifescenario-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lifescenario-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lifescenario-ai/data-model/lifescenario-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lifescenario-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/lifescenario-ai/security/lifescenario-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/lifescenario-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/lifescenario-ai/errors/lifescenario-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lifescenario-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lifescenario-ai/conformance/lifescenario-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lifescenario-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lifescenario-ai/llms/lifescenario-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lifescenario-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/lifescenario-ai/mcp/lifescenario-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lifescenario-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/lifescenario-ai/well-known/lifescenario-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lifescenario-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/lifescenario-ai/well-known/lifescenario-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lifescenario-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/lifescenario-ai/hosts/lifescenario-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lifescenario-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/lifescenario-ai/vendors/lifescenario-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lifescenario-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lifescenario-ai/security/lifescenario-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lifescenario-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lifescenario-ai/security/lifescenario-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lifescenario-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lifescenario.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://lifescenario.ai/about
- group: commercial
  title: ''
  type: Pricing
  url: https://lifescenario.ai/subscribe
- group: start
  title: ''
  type: SignUp
  url: https://lifescenario.ai/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lifescenario.ai/privacy-policy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://lifescenario.ai/.well-known/agent-skills/index.json
created: '2026-11-15'
description: Life Scenario is a Singapore‑based company that provides a gamified social‑emotional learning platform for children aged 6‑14. The web‑app lets kids practice real‑life situations, receive AI‑generated feedback on traits like empathy and confidence, and earn badges. Parents and educators can track progress via dashboards, while the service offers a read‑only public AI connector for assistants without requiring an account.
image: https://lifescenario.ai/images/share/default.jpg
json_schemas:
- name: JsonRpcRequest
  property_count: 4
  slug: lifescenario-ai-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: lifescenario-ai-json-rpc-response
jsonld:
- class_count: 2
  name: Lifescenario Ai Context
  property_count: 6
  slug: lifescenario-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at lifescenario.ai.
  name: Life Scenario MCP Server
  slug: lifescenario-ai-mcp-yml
modified: '2026-11-15'
name: Life Scenario
nav: Providers
network: true
overview: 'Life Scenario publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Health API and MCP API. Tagged areas include Education, Children, Social Emotional Learning, Gamified, and Artificial Intelligence.


  The Life Scenario catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Life Scenario''s developer surface includes documentation, pricing, signup flow, and 22 more developer resources.'
plans:
- name: Life Scenario Plans Pricing
  plan_count: 4
  slug: lifescenario-ai-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Life Scenario API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: lifescenario-ai-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 18.4
      score: 26.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.38
  coverage:
    artifact_dirs: 22
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 63.0
    developer_ergonomics: 15.6
    discoverability: 85.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lifescenario-ai/lifescenario-ai-2026-12-08T224634.png
security:
- kind: domain-security
  name: Life Scenario Domain Security
  slug: lifescenario-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Life Scenario Vulnerability Disclosure
  slug: lifescenario-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lifescenario-ai
tags:
- Education
- Children
- Social Emotional Learning
- Gamified
- Artificial Intelligence
website: https://lifescenario.ai/
---
