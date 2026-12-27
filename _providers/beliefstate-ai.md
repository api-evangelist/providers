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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: BeliefState Agentic Access
  operation_count: 40
  slug: beliefstate-ai-agentic-access
  summary_line: 40 operations · 13 acting
api_count: 1
apis:
- baseURL: https://beliefstate.ai
  baseurl_source: declared
  description: The Access API from BeliefState — 1 operation(s) for access.
  name: BeliefState Access API
  slug: beliefstate-ai-access-api
- baseURL: https://beliefstate.ai
  baseurl_source: declared
  description: The Beliefs API from BeliefState — 1 operation(s) for beliefs.
  name: BeliefState Beliefs API
  slug: beliefstate-ai-beliefs-api
- baseURL: https://beliefstate.ai
  baseurl_source: declared
  description: The Brief API from BeliefState — 2 operation(s) for brief.
  name: BeliefState Brief API
  slug: beliefstate-ai-brief-api
- baseURL: https://beliefstate.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Research API from BeliefState — 18 operation(s) for research.
  name: BeliefState Research API
  slug: beliefstate-ai-research-api
- baseURL: https://beliefstate.ai
  baseurl_source: declared
  description: The Research payments API from BeliefState — 16 operation(s) for research payments.
  name: BeliefState Research payments API
  slug: beliefstate-ai-research-payments-api
- baseURL: https://beliefstate.ai
  baseurl_source: declared
  description: The Sources API from BeliefState — 1 operation(s) for sources.
  name: BeliefState Sources API
  slug: beliefstate-ai-sources-api
- baseURL: https://beliefstate.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The Tickers API from BeliefState — 1 operation(s) for tickers.
  name: BeliefState Tickers API
  slug: beliefstate-ai-tickers-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/beliefstate-ai/capabilities/beliefstate-ai-capability-edges.yml
  title: BeliefState Business Capability Map
  type: CapabilityMap
  url: capabilities/beliefstate-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/beliefstate-ai/agentic-access/beliefstate-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/beliefstate-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/beliefstate-ai/plans/beliefstate-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beliefstate-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/beliefstate-ai/rules/beliefstate-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/beliefstate-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/beliefstate-ai/json-ld/beliefstate-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/beliefstate-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/beliefstate-ai/vocabulary/beliefstate-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/beliefstate-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/beliefstate-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/beliefstate-ai/data-model/beliefstate-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/beliefstate-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/beliefstate-ai/changelog/beliefstate-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/beliefstate-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/beliefstate-ai/conventions/beliefstate-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/beliefstate-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://beliefstate.ai/privacy#security
- group: auth
  href: https://artifacts.apis.io/beliefstate-ai/authentication/beliefstate-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beliefstate-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/beliefstate-ai/lifecycle/beliefstate-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/beliefstate-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/beliefstate-ai/errors/beliefstate-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/beliefstate-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/beliefstate-ai/conformance/beliefstate-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beliefstate-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/beliefstate-ai/llms/beliefstate-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beliefstate-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/beliefstate-ai/a2a/beliefstate-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/beliefstate-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/beliefstate-ai/mcp/beliefstate-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/beliefstate-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/beliefstate-ai/well-known/beliefstate-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/beliefstate-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/beliefstate-ai/well-known/beliefstate-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beliefstate-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/beliefstate-ai/hosts/beliefstate-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beliefstate-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/beliefstate-ai/vendors/beliefstate-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beliefstate-ai-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.beliefstate.ai/api-reference/beliefs/find-investor-beliefs-or-inspect-a-full-record
- group: auth
  href: https://artifacts.apis.io/beliefstate-ai/security/beliefstate-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/beliefstate-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/beliefstate-ai/security/beliefstate-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beliefstate-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beliefstate.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://beliefstate.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://beliefstate.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beliefstate.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beliefstate.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://beliefstate.ai/contact
- group: start
  title: ''
  type: GettingStarted
  url: https://beliefstate.ai/guides/ai-investing
- group: commercial
  href: https://artifacts.apis.io/beliefstate-ai/terms/beliefstate-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beliefstate-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beliefstate-ai/privacy/beliefstate-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beliefstate-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beliefstate-ai/eligibility/beliefstate-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beliefstate-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beliefstate-ai/ai-preferences/beliefstate-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beliefstate-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/beliefstate-ai/data-license/beliefstate-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beliefstate-ai-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://beliefstate.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://beliefstate.ai/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.beliefstate.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.beliefstate.ai/.well-known/skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://beliefstate.ai/openapi.json
  - status: null
    url: https://docs.beliefstate.ai/mcp
  - status: 401
    url: https://beliefstate.ai/mcp
  - status: 200
    url: https://beliefstate.ai/
  reason: partner-login
  state: gated
created: '2026-11-02'
description: BeliefState provides an AI-powered platform delivering top analyst research, price targets, and risk assessments directly to AI agents. Users can access curated investment theses, real-time market data, and customizable research feeds, enabling AI-driven decision making and automated analysis across stocks and sectors.
finops:
- has_sources: true
  method: derived
  name: BeliefState Finops
  primary_unit: ''
  service_category: ''
  slug: beliefstate-ai-finops
  template: true
image: https://beliefstate.ai/brand/beliefstate-x-pfp.png
json_schemas:
- name: X402BriefOverview
  property_count: 25
  slug: beliefstate-ai-x402-brief-overview
- name: X402_get_belief_Output
  property_count: 0
  slug: beliefstate-ai-x402-get-belief-output
- name: X402_get_beliefs_Output
  property_count: 0
  slug: beliefstate-ai-x402-get-beliefs-output
- name: X402_get_brief_Output
  property_count: 0
  slug: beliefstate-ai-x402-get-brief-output
- name: X402_get_context_assessment_Output
  property_count: 9
  slug: beliefstate-ai-x402-get-context-assessment-output
- name: X402_list_research_visuals_Output
  property_count: 0
  slug: beliefstate-ai-x402-list-research-visuals-output
jsonld:
- class_count: 23
  name: Beliefstate Ai Context
  property_count: 84
  slug: beliefstate-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.beliefstate.ai.
  name: BeliefState MCP Server
  slug: beliefstate-ai-mcp-yml
modified: '2026-11-02'
name: BeliefState
nav: Providers
network: true
overview: 'BeliefState publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Access API, Beliefs API, Brief API, and 4 more. Tagged areas include Artificial Intelligence, Finance, Research, Analytics, and Platform.


  The BeliefState catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BeliefState''s developer surface includes changelog, authentication, API reference, documentation, pricing, support, getting-started guide, and 34 more developer resources.'
plans:
- name: BeliefState Plans Pricing
  plan_count: 3
  slug: beliefstate-ai-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: BeliefState Rate Limits
  slug: beliefstate-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: BeliefState API Rules
  rule_count: 52
  severity_counts:
    error: 40
    hint: 0
    info: 6
    warn: 6
  slug: beliefstate-ai-rules
score:
  band: strong
  composite: 56.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.57
  coverage:
    artifact_dirs: 42
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 50.5
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: BeliefState Authentication
  slug: beliefstate-ai-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: BeliefState Domain Security
  slug: beliefstate-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: BeliefState Vulnerability Disclosure
  slug: beliefstate-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: beliefstate
  slug: beliefstate-ai-beliefstate
  url: https://artifacts.apis.io/beliefstate-ai/skills/beliefstate-ai-beliefstate.md
slug: beliefstate-ai
tags:
- Artificial Intelligence
- Finance
- Research
- Analytics
- Platform
website: https://beliefstate.ai/
---
