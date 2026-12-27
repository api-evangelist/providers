---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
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
    agent_card: false
    agent_skills: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Senlay Agentic Access
  operation_count: 14
  slug: senlay-cloud-agentic-access
  summary_line: 14 operations · 2 acting
api_count: 1
apis:
- baseURL: https://senlay.cloud
  baseurl_source: declared
  description: Agent registration and agent-readable context.
  name: Senlay Agents API
  slug: senlay-cloud-agents-api
- baseURL: https://senlay.cloud
  baseurl_source: declared
  description: Versioned physical-world layers, open provider catalog, and coordinate-specific layer context.
  name: Senlay Layer Stack API
  slug: senlay-cloud-layer-stack-api
- baseURL: https://senlay.cloud
  baseurl_source: declared
  description: Structured physical-world context responses.
  name: Senlay Physical World Model API
  slug: senlay-cloud-physical-world-model-api
- baseURL: https://senlay.cloud
  baseurl_source: declared
  description: Public helper endpoints and pages.
  name: Senlay Public API
  slug: senlay-cloud-public-api
- baseURL: https://senlay.cloud
  baseurl_source: declared
  description: Coordinate-level threshold events and unknowns for operator review; not a safety authority.
  name: Senlay Risk Events API
  slug: senlay-cloud-risk-events-api
- baseURL: https://senlay.cloud
  baseurl_source: declared
  description: No-key browser/chat-agent trial endpoints.
  name: Senlay Trial API
  slug: senlay-cloud-trial-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/senlay-cloud/capabilities/senlay-cloud-capability-edges.yml
  title: Senlay Business Capability Map
  type: CapabilityMap
  url: capabilities/senlay-cloud-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/senlay-cloud/agentic-access/senlay-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/senlay-cloud-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/senlay-cloud/plans/senlay-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/senlay-cloud-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/senlay-cloud/rules/senlay-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/senlay-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/senlay-cloud/json-ld/senlay-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/senlay-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/senlay-cloud/vocabulary/senlay-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/senlay-cloud-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/senlay-cloud/data-model/senlay-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/senlay-cloud-data-model.yml
- group: auth
  href: https://artifacts.apis.io/senlay-cloud/authentication/senlay-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/senlay-cloud-authentication.yml
- group: design
  href: https://artifacts.apis.io/senlay-cloud/errors/senlay-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/senlay-cloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/senlay-cloud/conformance/senlay-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/senlay-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/senlay-cloud/llms/senlay-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/senlay-cloud-llms.txt
- group: other
  href: https://artifacts.apis.io/senlay-cloud/hosts/senlay-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/senlay-cloud-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://senlay.cloud/register.html
- group: auth
  href: https://artifacts.apis.io/senlay-cloud/security/senlay-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/senlay-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://senlay.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://senlay.cloud/docs.html
- group: docs
  title: ''
  type: APIReference
  url: https://senlay.cloud/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://senlay.cloud/docs.html#quick-start
- group: commercial
  title: ''
  type: Pricing
  url: https://senlay.cloud/pricing.html
- group: operate
  title: ''
  type: Support
  url: https://senlay.cloud/support.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://senlay.cloud/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://senlay.cloud/terms.html
- group: operate
  title: ''
  type: Roadmap
  url: https://senlay.cloud/roadmap.html
created: '2026-11-24'
description: Senlay provides physical‑world intelligence for autonomous systems, aggregating environmental observations, forecast models and sensor data into structured, source‑aware context. The platform serves drones, marine robots, field robotics and other autonomous applications, offering APIs for weather, tides, terrain, hazards and sensor networks, with provenance and freshness metadata.
image: https://senlay.cloud/assets/brand/LogoTransparentBackground.png
json_schemas:
- name: AgentRegisterResponse
  property_count: 8
  slug: senlay-cloud-agent-register-response
- name: LayerContextResponse
  property_count: 7
  slug: senlay-cloud-layer-context-response
- name: PwmEvidenceResponse
  property_count: 19
  slug: senlay-cloud-pwm-evidence-response
- name: PwmResponse
  property_count: 18
  slug: senlay-cloud-pwm-response
- name: RiskEventsRequest
  property_count: 6
  slug: senlay-cloud-risk-events-request
- name: RiskEventsResponse
  property_count: 16
  slug: senlay-cloud-risk-events-response
jsonld:
- class_count: 36
  name: Senlay Cloud Context
  property_count: 162
  slug: senlay-cloud-context
layout: provider
modified: '2026-11-24'
name: Senlay
nav: Providers
network: true
overview: 'Senlay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Agents API, Layer Stack API, Physical World Model API, and 3 more. Tagged areas include Physical-World, Artificial Intelligence, Robotics, Sensors, and Data Intelligence.


  The Senlay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Senlay''s developer surface includes authentication, signup flow, documentation, API reference, getting-started guide, pricing, support, and 16 more developer resources.'
plans:
- name: Senlay Plans Pricing
  plan_count: 1
  slug: senlay-cloud-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Senlay API Rules
  rule_count: 58
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 4
  slug: senlay-cloud-rules
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.7
  coverage:
    artifact_dirs: 21
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 75.4
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Senlay Authentication
  slug: senlay-cloud-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Senlay Domain Security
  slug: senlay-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: senlay-cloud
tags:
- Physical-World
- Artificial Intelligence
- Robotics
- Sensors
- Data Intelligence
website: https://senlay.cloud/
---
