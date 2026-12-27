---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: PromptArmor Agentic Access
  operation_count: 3
  slug: prompt-armor-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.promptarmor.com
  baseurl_source: declared
  description: Analyze LLM input and output through the detector engine.
  name: PromptArmor Analyze API
  slug: prompt-armor-analyze-api
- baseURL: https://api.promptarmor.com
  baseurl_source: declared
  description: Single-call content verdict against the detection engine.
  name: PromptArmor Content Check API
  slug: prompt-armor-content-check-api
artifact_total: 19
collections:
- collection_type: open
  name: PromptArmor Analyze API
  slug: open-prompt-armor-analyze-api
- collection_type: open
  name: PromptArmor Analyze Content Check API
  slug: open-prompt-armor-content-check-api
- collection_type: open
  name: PromptArmor API
  slug: open-prompt-armor
common:
- group: design
  href: https://artifacts.apis.io/prompt-armor/rules/prompt-armor-rules.yml
  title: ''
  type: Spectral
  url: rules/prompt-armor-rules.yml
- group: design
  href: https://artifacts.apis.io/prompt-armor/json-ld/prompt-armor-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prompt-armor-context.jsonld
- group: design
  href: https://artifacts.apis.io/prompt-armor/vocabulary/prompt-armor-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prompt-armor-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/prompt-armor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prompt-armor/data-model/prompt-armor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prompt-armor-data-model.yml
- group: design
  href: https://artifacts.apis.io/prompt-armor/errors/prompt-armor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prompt-armor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prompt-armor/conformance/prompt-armor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prompt-armor-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prompt-armor/llms/prompt-armor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prompt-armor-llms.txt
- group: other
  href: https://artifacts.apis.io/prompt-armor/hosts/prompt-armor-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prompt-armor-hosts.yml
- group: other
  href: https://artifacts.apis.io/prompt-armor/vendors/prompt-armor-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/prompt-armor-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.promptarmor.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.promptarmor.com/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://www.promptarmor.com/connectors/swagger
- group: commercial
  title: ''
  type: Pricing
  url: https://www.promptarmor.com/pricing
- group: other
  href: https://artifacts.apis.io/prompt-armor/capabilities/prompt-armor-capability-edges.yml
  title: PromptArmor Business Capability Map
  type: X-CapabilityMap
  url: capabilities/prompt-armor-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/prompt-armor/agentic-access/prompt-armor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prompt-armor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/prompt-armor/security/prompt-armor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/prompt-armor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/prompt-armor/security/prompt-armor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prompt-armor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/prompt-armor/authentication/prompt-armor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prompt-armor-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/promptarmor
- group: company
  title: ''
  type: Website
  url: https://www.promptarmor.com/
- group: docs
  title: ''
  type: Documentation
  url: https://promptarmor.readme.io/
- group: commercial
  href: https://artifacts.apis.io/prompt-armor/plans/prompt-armor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prompt-armor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/prompt-armor/rate-limits/prompt-armor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prompt-armor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/prompt-armor/finops/prompt-armor-finops.yml
  title: ''
  type: FinOps
  url: finops/prompt-armor-finops.yml
coverage:
  checked: '2026-12-19'
  detail: API spec endpoints are protected by Cloudflare bot verification and a password gate, preventing unauthenticated access.
  evidence:
  - status: rendered
    url: https://api.promptarmor.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-06-20'
description: PromptArmor (YC W24) provides an AI risk intelligence platform that protects enterprises from advanced prompt injection, data exfiltration, phishing, and system manipulation threats in large language model applications. The service offers real‑time analysis of both inputs and outputs, leveraging continuously updated threat detectors to deliver fast verdicts such as "containsInjection" that enable applications to automatically block or allow content. By monitoring AI interactions across vendors, PromptArmor helps organizations maintain compliance, reduce third‑party risk, and stay ahead of emerging AI‑driven attack vectors, delivering actionable insights and adaptive protection for production AI workloads.
finops:
- has_sources: true
  method: generated
  name: PromptArmor Finops
  primary_unit: ''
  service_category: Security
  slug: prompt-armor-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prompt-armor.png
json_schemas:
- name: AnalyzeRequest
  property_count: 3
  slug: prompt-armor-analyze-request
- name: AnalyzeResponse
  property_count: 2
  slug: prompt-armor-analyze-response
- name: CheckContentRequest
  property_count: 3
  slug: prompt-armor-check-content-request
- name: CheckContentResponse
  property_count: 1
  slug: prompt-armor-check-content-response
jsonld:
- class_count: 4
  name: Prompt Armor Context
  property_count: 5
  slug: prompt-armor-context
layout: provider
modified: '2026-06-20'
name: PromptArmor
nav: Providers
network: true
overview: 'PromptArmor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Analyze API and Content Check API. Tagged areas include Artificial Intelligence, LLM, Security, Prompt Injection, and Threat Detection.


  The PromptArmor catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PromptArmor''s developer surface includes API reference, pricing, authentication, documentation, and 21 more developer resources.'
plans:
- name: PromptArmor Plans Pricing
  plan_count: 2
  slug: prompt-armor-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: PromptArmor Rate Limits
  slug: prompt-armor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: PromptArmor API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: prompt-armor-rules
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 15.1
      score: 25.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.23
  coverage:
    artifact_dirs: 29
    catalog_earned: 66.8
    catalog_earned_first_party: 8.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.8
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 65.0
    developer_ergonomics: 22.7
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 35.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/prompt-armor/prompt-armor-2026-06-20T192253.png
security:
- kind: authentication
  name: PromptArmor Authentication
  slug: prompt-armor-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: PromptArmor Domain Security
  slug: prompt-armor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PromptArmor Vulnerability Disclosure
  slug: prompt-armor-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: prompt-armor-analyze-llm
  slug: prompt-armor-analyze-llm
  url: https://artifacts.apis.io/prompt-armor/skills/prompt-armor-analyze-llm.md
slug: prompt-armor
tags:
- Artificial Intelligence
- LLM
- Security
- Prompt Injection
- Threat Detection
website: https://www.promptarmor.com/
---
