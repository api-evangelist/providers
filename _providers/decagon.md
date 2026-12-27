---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Decagon Agentic Access
  operation_count: 9
  slug: decagon-agentic-access
  summary_line: 9 operations · 5 acting
api_count: 1
apis:
- description: Decagon AI Agents Studio is the enterprise platform for authoring, deploying, testing, and operating AI agents using Agent Operating Procedures (AOPs) - natural-language workflows that drive agent beh
  name: Decagon AI Agents Studio
  slug: ai-agents-studio
- baseURL: https://api.decagon.ai
  baseurl_source: declared
  description: The Agent Versioning API from Decagon — 4 operation(s) for agent versioning.
  name: Decagon Agent Versioning API
  slug: decagon-agent-versioning-api
- baseURL: https://api.decagon.ai
  baseurl_source: declared
  description: The Simulation API from Decagon — 2 operation(s) for simulation.
  name: Decagon Simulation API
  slug: decagon-simulation-api
- baseURL: https://api.decagon.ai
  baseurl_source: declared
  description: The Simulations API from Decagon — 1 operation(s) for simulations.
  name: Decagon Simulations API
  slug: decagon-simulations-api
artifact_total: 34
common:
- group: agent
  href: https://artifacts.apis.io/decagon/agentic-access/decagon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/decagon-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/decagon/rules/decagon-rules.yml
  title: ''
  type: Spectral
  url: rules/decagon-rules.yml
- group: design
  href: https://artifacts.apis.io/decagon/json-ld/decagon-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/decagon-context.jsonld
- group: design
  href: https://artifacts.apis.io/decagon/vocabulary/decagon-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/decagon-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/decagon/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/decagon/data-model/decagon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/decagon-data-model.yml
- group: design
  href: https://artifacts.apis.io/decagon/conventions/decagon-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/decagon-conventions.yml
- group: design
  href: https://artifacts.apis.io/decagon/conventions/decagon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/decagon-conventions.yml
- group: design
  href: https://artifacts.apis.io/decagon/errors/decagon-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/decagon-problem-types.yml
- group: design
  href: https://artifacts.apis.io/decagon/conformance/decagon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/decagon-conformance.yml
- group: agent
  href: https://artifacts.apis.io/decagon/llms/decagon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/decagon-llms.txt
- group: auth
  href: https://artifacts.apis.io/decagon/well-known/decagon-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/decagon-security.txt
- group: agent
  href: https://artifacts.apis.io/decagon/well-known/decagon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/decagon-well-known.yml
- group: other
  href: https://artifacts.apis.io/decagon/hosts/decagon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/decagon-hosts.yml
- group: build
  href: https://artifacts.apis.io/decagon/integrations/decagon-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/decagon-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/decagon/vendors/decagon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/decagon-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://decagon.ai/blog/pricing-ai-agents
- group: auth
  href: https://artifacts.apis.io/decagon/authentication/decagon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/decagon-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/decagon/plans/decagon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/decagon-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/decagon/rate-limits/decagon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/decagon-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/decagon/finops/decagon-finops.yml
  title: ''
  type: FinOps
  url: finops/decagon-finops.yml
- group: auth
  href: https://artifacts.apis.io/decagon/security/decagon-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/decagon-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/decagon/security/decagon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/decagon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://decagon.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.decagon.ai
- group: company
  title: ''
  type: Blog
  url: https://decagon.ai/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/decagon-ai
- group: learn
  title: Decagon University
  type: Training
  url: https://decagon.ai/university
- group: other
  title: Resource Hub
  type: Resources
  url: https://decagon.ai/resources
- group: docs
  title: Glossary
  type: Reference
  url: https://decagon.ai/glossary
- group: other
  title: ''
  type: Customers
  url: ''
- group: agent
  title: ''
  type: LlmsText
  url: https://decagon.ai/llms.txt
- group: company
  title: ''
  type: About
  url: https://decagon.ai/about
- group: other
  title: ''
  type: ProductOverview
  url: https://decagon.ai/product/overview
- group: other
  title: ''
  type: Voice
  url: https://decagon.ai/product/voice
- group: other
  title: ''
  type: Chat
  url: https://decagon.ai/product/chat
- group: other
  title: ''
  type: Email
  url: https://decagon.ai/product/email
- group: other
  title: ''
  type: AgentOperatingProcedures
  url: https://decagon.ai/product/aop
- group: build
  title: ''
  type: Integrations
  url: https://decagon.ai/product/integrations
- group: other
  title: ''
  type: Experiments
  url: https://decagon.ai/product/experiments
- group: design
  title: ''
  type: TestingQA
  url: https://decagon.ai/product/testing-qa
- group: other
  title: ''
  type: InsightsReporting
  url: https://decagon.ai/product/insights-and-reporting
- group: other
  title: ''
  type: Watchtower
  url: https://decagon.ai/product/watchtower
- group: other
  title: ''
  type: Suggestions
  url: https://decagon.ai/product/suggestions
- group: start
  title: ''
  type: IndustryRetail
  url: https://decagon.ai/industry/retail
- group: start
  title: ''
  type: IndustryTravelHospitality
  url: https://decagon.ai/industry/travel-hospitality
- group: start
  title: ''
  type: IndustryTechnology
  url: https://decagon.ai/industry/technology
- group: start
  title: ''
  type: IndustryFinancialServices
  url: https://decagon.ai/industry/financial-services
- group: start
  title: ''
  type: IndustryHealthWellness
  url: https://decagon.ai/industry/health-wellness
- group: start
  title: ''
  type: IndustryMedia
  url: https://decagon.ai/industry/media
- group: start
  title: ''
  type: IndustryTelecommunications
  url: https://decagon.ai/industry/telecommunication
- group: other
  title: ''
  type: CaseStudies
  url: https://decagon.ai/case-studies
- group: other
  title: ''
  type: Glossary
  url: https://decagon.ai/glossary
- group: auth
  title: ''
  type: Security
  url: https://decagon.ai/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.decagon.ai/
- group: commercial
  title: ''
  type: Privacy
  url: https://decagon.ai/legal/privacy
- group: company
  title: ''
  type: Careers
  url: https://decagon.ai/careers
- group: start
  title: ''
  type: Login
  url: https://decagon.ai/signin
- group: operate
  title: ''
  type: ContactSales
  url: https://decagon.ai/get-a-demo
- group: company
  title: ''
  type: Twitter
  url: https://x.com/DecagonAI
- group: other
  href: https://artifacts.apis.io/decagon/privacy/decagon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/decagon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/decagon/compliance/decagon-compliance.yml
  title: ''
  type: Attestations
  url: compliance/decagon-compliance.yml
coverage:
  checked: '2026-12-08'
  detail: Fetched https://api.decagon.ai/v1/openapi.json returned an empty OpenAPI document without paths, so no usable spec is available.
  evidence:
  - status: 200
    url: https://api.decagon.ai/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-23'
description: Decagon is an enterprise AI customer service platform that builds and operates voice, chat, and email AI agents on top of natural-language Agent Operating Procedures (AOPs). The platform includes the AI Agents Studio for authoring agents, Watchtower for continuous quality assurance, Voice of the Customer analytics, A/B testing and simulations, and tool connectors for back-office integrations. Decagon is enterprise sales-led; its developer documentation is gated behind an access code and no self-serve public API is published.
features:
- description: Natural-language workflows that define agent behavior without complex configuration languages.
  name: Agent Operating Procedures (AOPs)
- description: Build, deploy, test, and optimize AI agents across voice, chat, and email channels.
  name: AI Agents Studio
- description: Natural-dialogue voice agents with brand customization.
  name: Voice AI Agents
- description: Continuous quality assurance for live agent conversations.
  name: Watchtower
- description: Analytics suite extracting insights from customer conversations.
  name: Voice of the Customer
- description: Testing and optimization tooling including multivariate testing and conversation simulations.
  name: A/B Testing & Simulations
- description: Integrations to back-office systems and knowledge bases for agent grounding.
  name: Tool Connectors
finops:
- has_sources: false
  method: generated
  name: Decagon Finops
  primary_unit: ''
  service_category: API
  slug: decagon-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/decagon.png
json_schemas:
- name: AgentVersionListResponse
  property_count: 2
  slug: decagon-agent-version-list-response
- name: AgentVersionPublishRequest
  property_count: 2
  slug: decagon-agent-version-publish-request
- name: AgentVersionPublishResponse
  property_count: 7
  slug: decagon-agent-version-publish-response
- name: EnvironmentAgentVersionListResponse
  property_count: 2
  slug: decagon-environment-agent-version-list-response
- name: EnvironmentAgentVersionPromoteRequest
  property_count: 1
  slug: decagon-environment-agent-version-promote-request
- name: EnvironmentAgentVersion
  property_count: 5
  slug: decagon-environment-agent-version
- name: SimulationListResponse
  property_count: 2
  slug: decagon-simulation-list-response
- name: SimulationRunBatchObject
  property_count: 2
  slug: decagon-simulation-run-batch-object
- name: SimulationRunCreateRequest
  property_count: 5
  slug: decagon-simulation-run-create-request
- name: SimulationRunCreateResponse
  property_count: 2
  slug: decagon-simulation-run-create-response
jsonld:
- class_count: 25
  name: Decagon Context
  property_count: 33
  slug: decagon-context
layout: provider
modified: '2026-08-08'
name: Decagon
nav: Providers
network: true
overview: 'Decagon publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Agent Versioning API, Simulation API, Simulations API, and 1 more. Tagged areas include Agents, Artificial Intelligence, Chat, Conversational AI, and Customer Experience.


  The Decagon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Decagon''s developer surface includes pricing, authentication, documentation, engineering blog, training material, privacy policy, and 55 more developer resources.'
plans:
- name: Decagon Plans Pricing
  plan_count: 1
  slug: decagon-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 2
  name: Decagon Rate Limits
  slug: decagon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Decagon API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: decagon-rules
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 17.9
      score: 21.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.87
  coverage:
    artifact_dirs: 30
    catalog_earned: 61.8
    catalog_earned_first_party: 0.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 76.8
    developer_ergonomics: 32.0
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 43.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/decagon/decagon-2026-06-20T175849.png
security:
- kind: authentication
  name: Decagon Authentication
  slug: decagon-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Decagon Domain Security
  slug: decagon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Decagon Vulnerability Disclosure
  slug: decagon-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: decagon-publish-and-promote-agent-version
  slug: decagon-publish-and-promote-agent-version
  url: https://artifacts.apis.io/decagon/skills/decagon-publish-and-promote-agent-version.md
slug: decagon
tags:
- Agents
- Artificial Intelligence
- Chat
- Conversational AI
- Customer Experience
- Customer Service
- Enterprise
- Voice
use_cases:
- description: Resolve customer support inquiries autonomously across voice, chat, and email.
  name: Customer Service Automation
- description: Replace traditional IVR with natural conversational voice agents.
  name: Voice IVR Replacement
- description: Surface customer insights and operational issues from conversation data.
  name: Conversation Intelligence
website: https://decagon.ai
---
