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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: Spendline Agentic Access
  operation_count: 25
  slug: spendline-ai-agentic-access
  summary_line: 25 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://www.spendline.ai
  baseurl_source: declared
  description: Pre-spend financial controls.
  name: Spendline Budgets API
  slug: spendline-ai-budgets-api
- baseURL: https://www.spendline.ai
  baseurl_source: declared
  description: The connect API from Spendline — 2 operation(s) for connect.
  name: Spendline Connect API
  slug: spendline-ai-connect-api
- baseURL: https://www.spendline.ai
  baseurl_source: declared
  description: Public, unauthenticated machine-readable descriptions.
  name: Spendline Discovery API
  slug: spendline-ai-discovery-api
- baseURL: https://www.spendline.ai
  baseurl_source: declared
  description: Agent-initiated, human-authorized provisioning.
  name: Spendline Onboarding API
  slug: spendline-ai-onboarding-api
- baseURL: https://www.spendline.ai
  baseurl_source: declared
  description: Model and token restrictions.
  name: Spendline Policies API
  slug: spendline-ai-policies-api
- baseURL: https://www.spendline.ai
  baseurl_source: declared
  description: The request path. Route AI traffic through these.
  name: Spendline Proxy API
  slug: spendline-ai-proxy-api
- baseURL: https://www.spendline.ai
  baseurl_source: declared
  description: Cost optimization in the request path.
  name: Spendline Rerouting API
  slug: spendline-ai-rerouting-api
- baseURL: https://www.spendline.ai
  baseurl_source: declared
  description: Prove the integration works and is attributed.
  name: Spendline Verification API
  slug: spendline-ai-verification-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/spendline-ai/capabilities/spendline-ai-capability-edges.yml
  title: Spendline Business Capability Map
  type: CapabilityMap
  url: capabilities/spendline-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/spendline-ai/agentic-access/spendline-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spendline-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/spendline-ai/rules/spendline-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/spendline-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/spendline-ai/json-ld/spendline-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spendline-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/spendline-ai/vocabulary/spendline-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spendline-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/spendline-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/spendline-ai/data-model/spendline-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spendline-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/spendline-ai/conventions/spendline-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/spendline-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/spendline-ai/conventions/spendline-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spendline-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.spendline.ai/security/
- group: auth
  href: https://artifacts.apis.io/spendline-ai/authentication/spendline-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spendline-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/spendline-ai/errors/spendline-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spendline-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spendline-ai/conformance/spendline-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spendline-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spendline-ai/llms/spendline-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spendline-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/spendline-ai/well-known/spendline-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spendline-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/spendline-ai/hosts/spendline-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spendline-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spendline.ai/terms/
- group: operate
  title: ''
  type: Support
  url: https://www.spendline.ai/support/
- group: auth
  title: ''
  type: Security
  url: https://www.spendline.ai/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spendline.ai/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.spendline.ai/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://www.spendline.ai/guides/
- group: docs
  title: ''
  type: APIReference
  url: https://www.spendline.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/spendline-ai/security/spendline-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spendline-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/spendline-ai/security/spendline-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spendline-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spendline-ai/security/spendline-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spendline-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spendline.ai/
created: '2026-11-25'
description: Spendline provides AI cost controls for B2B software companies, allowing businesses to set budgets, monitor AI usage per customer, and prevent overspending. The platform routes supported AI requests, records attributed costs, and applies configurable controls to ensure AI spend stays within defined limits. It offers integration guides, dashboards, and detailed reporting to help finance and engineering teams manage AI budgets effectively.
image: https://www.spendline.ai/og-image.png
json_schemas:
- name: Budget
  property_count: 8
  slug: spendline-ai-budget
- name: Policy
  property_count: 9
  slug: spendline-ai-policy
- name: Reroute
  property_count: 5
  slug: spendline-ai-reroute
jsonld:
- class_count: 5
  name: Spendline Ai Context
  property_count: 22
  slug: spendline-ai-context
layout: provider
modified: '2026-11-25'
name: Spendline
nav: Providers
network: true
overview: 'Spendline publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Budgets API, Connect API, Discovery API, and 5 more. Tagged areas include Artificial Intelligence, FinOps, B2B, Cost Management, and Software-as-a-Service.


  The Spendline catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Spendline''s developer surface includes authentication, support, pricing, documentation, API reference, and 22 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Spendline API Rules
  rule_count: 60
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 4
  slug: spendline-ai-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.81
  coverage:
    artifact_dirs: 22
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 67.8
    developer_ergonomics: 34.3
    discoverability: 73.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.8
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Spendline Authentication
  slug: spendline-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Spendline Domain Security
  slug: spendline-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Spendline Vulnerability Disclosure
  slug: spendline-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Spendline Trust Center
  slug: spendline-ai-trust-center
  summary_line: GDPR
skill_count: 4
skills:
- name: spendline-ai-connect-plan
  slug: spendline-ai-connect-plan
  url: https://artifacts.apis.io/spendline-ai/skills/spendline-ai-connect-plan.md
- name: spendline-ai-create-and-view-budget
  slug: spendline-ai-create-and-view-budget
  url: https://artifacts.apis.io/spendline-ai/skills/spendline-ai-create-and-view-budget.md
- name: spendline-ai-onboarding
  slug: spendline-ai-onboarding
  url: https://artifacts.apis.io/spendline-ai/skills/spendline-ai-onboarding.md
- name: spendline-ai-reroute-create-and-list
  slug: spendline-ai-reroute-create-and-list
  url: https://artifacts.apis.io/spendline-ai/skills/spendline-ai-reroute-create-and-list.md
slug: spendline-ai
tags:
- Artificial Intelligence
- FinOps
- B2B
- Cost Management
- Software-as-a-Service
website: https://www.spendline.ai/
---
