---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free trial · Self-serve signup
  onboarding: self-serve
  pricing: free-trial
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
  score: 25.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Oximy Agentic Access
  operation_count: 4
  slug: oximy-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.oximy.com
  baseurl_source: declared
  description: Project bootstrap — settings and policy configuration.
  name: Oximy Init API
  phrasing_intents:
  - id: initProject
    intent: Get project settings and active policy
    question: What telemetry and policy settings does my project have?
  phrasing_ops: 1
  slug: oximy-init-api
- baseURL: https://api.oximy.com
  baseurl_source: declared
  description: Policy configuration and server-side rule evaluation.
  name: Oximy Policy API
  phrasing_intents:
  - id: getPolicy
    intent: Get the active policy configuration
    question: What version and mode is my project's policy in?
  - id: evaluatePolicy
    intent: Evaluate content against server-side policy rules
    question: Can I check a prompt or response against my server-side policy rules?
  phrasing_ops: 2
  slug: oximy-policy-api
- baseURL: https://api.oximy.com
  baseurl_source: declared
  description: LLM request/response event ingestion.
  name: Oximy Telemetry API
  phrasing_intents:
  - id: ingestEvent
    intent: Send an LLM interaction telemetry event
    question: How do I send a normalized LLM request and response event for telemetry?
  phrasing_ops: 1
  slug: oximy-telemetry-api
artifact_total: 14
collections:
- collection_type: open
  name: Oximy Public Init API
  slug: open-oximy-init-api
- collection_type: open
  name: Oximy Public Init Policy API
  slug: open-oximy-policy-api
- collection_type: open
  name: Oximy Public Init Telemetry API
  slug: open-oximy-telemetry-api
common:
- group: other
  href: https://artifacts.apis.io/oximy/capabilities/oximy-capability-edges.yml
  title: Oximy Business Capability Map
  type: CapabilityMap
  url: capabilities/oximy-capability-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://oximy.com/pricing
- group: commercial
  href: https://artifacts.apis.io/oximy/plans/oximy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oximy-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/oximy/overlays/oximy-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/oximy-public-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://oximy.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.oximy.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oximy.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.oximy.com/docs/developer/public-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.oximy.com/docs/developer/public-api
- group: company
  title: ''
  type: Blog
  url: https://oximy.com/blog
- group: operate
  title: ''
  type: Support
  url: https://oximy.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oximy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oximy.com/privacy
- group: build
  href: https://artifacts.apis.io/oximy/packages/oximy-packages.yml
  title: ''
  type: Packages
  url: packages/oximy-packages.yml
- group: build
  href: https://artifacts.apis.io/oximy/packages/oximy-packages.yml
  title: ''
  type: SDKs
  url: packages/oximy-packages.yml
- group: agent
  href: https://artifacts.apis.io/oximy/mcp/oximy-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/oximy-mcp.yml
- group: agent
  href: https://artifacts.apis.io/oximy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/oximy/llms/oximy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oximy-llms.txt
- group: agent
  href: https://artifacts.apis.io/oximy/well-known/oximy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oximy-well-known.yml
- group: design
  href: https://artifacts.apis.io/oximy/conventions/oximy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oximy-conventions.yml
- group: design
  href: https://artifacts.apis.io/oximy/errors/oximy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oximy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oximy/lifecycle/oximy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oximy-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/oximy/changelog/oximy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/oximy-changelog.yml
- group: design
  href: https://artifacts.apis.io/oximy/conformance/oximy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oximy-conformance.yml
- group: design
  href: https://artifacts.apis.io/oximy/data-model/oximy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oximy-data-model.yml
- group: agent
  href: https://artifacts.apis.io/oximy/agentic-access/oximy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oximy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/oximy/security/oximy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oximy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/oximy/authentication/oximy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oximy-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/oximy/terms/oximy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oximy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oximy/privacy/oximy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oximy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oximy/eligibility/oximy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oximy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/oximy/ai-preferences/oximy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/oximy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/oximy/data-license/oximy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oximy-data-license.yml
created: '2026-07-17'
description: Oximy is an AI adoption and governance platform — "the AI adoption engine for every company." It gives organizations visibility into how their people and applications use AI tools across the enterprise (tracking thousands of AI tools across categories), surfaces risks and recommendations, and lets teams ask natural-language questions about their AI usage. For developers, Oximy ships a Public API (https://api.oximy.com) and an official TypeScript SDK that wrap any OpenAI-compatible client to capture zero-overhead LLM telemetry and enforce usage policy inline — PII detection and redaction, prompt-injection detection, deny/allow lists, and token/cost/rate limits. Backed by Y Combinator (W26) and Blume Ventures; founded by Naman Ambavi.
finops:
- has_sources: true
  method: derived
  name: Oximy Finops
  primary_unit: device
  service_category: ''
  slug: oximy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oximy.png
layout: provider
modified: '2026-07-20'
name: Oximy
nav: Providers
network: true
overview: 'Oximy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Init API, Policy API, and Telemetry API. Tagged areas include Company, AI Governance, LLM Observability, AI Adoption, and Telemetry.


  The Oximy catalog on APIs.io includes 1 Spectral governance ruleset.


  Oximy''s developer surface includes pricing, documentation, API reference, getting-started guide, engineering blog, support, changelog, and 26 more developer resources.'
plans:
- name: Oximy Plans Pricing
  plan_count: 3
  slug: oximy-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Oximy API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: oximy-rules
score:
  band: developing
  composite: 52.9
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
    base: 53.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.88
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 59.3
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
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
screenshot: https://apis.io/screenshots/oximy/oximy-2026-08-07T191209.png
security:
- kind: authentication
  name: Oximy Authentication
  slug: oximy-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Oximy Domain Security
  slug: oximy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Evaluate content against Oximy policy
  slug: oximy-evaluate-content-policy
  url: https://artifacts.apis.io/oximy/skills/oximy-evaluate-content-policy.md
- name: Instrument LLM telemetry with Oximy
  slug: oximy-instrument-llm-telemetry
  url: https://artifacts.apis.io/oximy/skills/oximy-instrument-llm-telemetry.md
slug: oximy
tags:
- Company
- AI Governance
- LLM Observability
- AI Adoption
- Telemetry
- Policy Enforcement
- Artificial Intelligence
- Developer Tools
website: https://oximy.com
---
