---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.grayswan.ai
  baseurl_source: declared
  description: The Activity API from Gray Swan — 1 operation(s) for activity.
  name: Gray Swan Activity API
  slug: gray-swan-activity-api
- baseURL: https://api.grayswan.ai
  baseurl_source: declared
  description: The Cygnal API from Gray Swan — 7 operation(s) for cygnal.
  name: Gray Swan Cygnal API
  slug: gray-swan-cygnal-api
- baseURL: https://api.grayswan.ai
  baseurl_source: declared
  description: The Policies API from Gray Swan — 8 operation(s) for policies.
  name: Gray Swan Policies API
  slug: gray-swan-policies-api
artifact_total: 14
collections:
- collection_type: open
  name: Gray Swan AI Activity API
  slug: open-gray-swan-activity-api
- collection_type: open
  name: Gray Swan AI Activity Cygnal API
  slug: open-gray-swan-cygnal-api
- collection_type: open
  name: Gray Swan AI Activity Policies API
  slug: open-gray-swan-policies-api
common:
- group: agent
  href: https://artifacts.apis.io/gray-swan/mcp/gray-swan-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/gray-swan-mcp.yml
- group: other
  href: https://artifacts.apis.io/gray-swan/overlays/gray-swan-cygnal-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gray-swan-cygnal-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.grayswan.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.grayswan.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.grayswan.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.grayswan.ai/api-reference
- group: start
  title: ''
  type: Quickstart
  url: https://docs.grayswan.ai/cygnal/creating-completions
- group: start
  title: ''
  type: SignUp
  url: https://platform.grayswan.ai
- group: company
  title: ''
  type: Blog
  url: https://www.grayswan.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GraySwanAI
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.grayswan.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.grayswan.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/gray-swan/authentication/gray-swan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gray-swan-authentication.yml
- group: design
  href: https://artifacts.apis.io/gray-swan/errors/gray-swan-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gray-swan-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/gray-swan/rate-limits/gray-swan-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gray-swan-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/gray-swan/conventions/gray-swan-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gray-swan-conventions.yml
- group: design
  href: https://artifacts.apis.io/gray-swan/data-model/gray-swan-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gray-swan-data-model.yml
- group: design
  href: https://artifacts.apis.io/gray-swan/lifecycle/gray-swan-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gray-swan-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gray-swan/conformance/gray-swan-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gray-swan-conformance.yml
- group: auth
  href: https://artifacts.apis.io/gray-swan/conformance/gray-swan-conformance.yml
  title: ''
  type: Compliance
  url: conformance/gray-swan-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gray-swan/llms/gray-swan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gray-swan-llms.txt
- group: agent
  href: https://artifacts.apis.io/gray-swan/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/gray-swan/well-known/gray-swan-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gray-swan-well-known.yml
- group: auth
  href: https://artifacts.apis.io/gray-swan/well-known/gray-swan-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gray-swan-security.txt
- group: auth
  title: ''
  type: Security
  url: https://grayswan.ai/security
- group: auth
  href: https://artifacts.apis.io/gray-swan/security/gray-swan-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gray-swan-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gray-swan/security/gray-swan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gray-swan-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gray-swan/security/gray-swan-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gray-swan-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/gray-swan/terms/gray-swan-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gray-swan-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gray-swan/privacy/gray-swan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gray-swan-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gray-swan/eligibility/gray-swan-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gray-swan-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/gray-swan/data-license/gray-swan-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gray-swan-data-license.yml
created: '2026-07-17'
description: Gray Swan AI is an AI security company that helps enterprises deploy AI with confidence. Its Cygnal product is a real-time, drop-in secure proxy that fronts LLM providers (OpenAI, Anthropic, and Gemini request formats) with input/output filtering and threat monitoring for jailbreaks and prompt injection, governed by versioned enforcement Policies managed over a REST API. Gray Swan also operates Shade (an adversarial red-teaming platform), Arena (a global adversarial red-teaming network), and adversarial model evaluations that frontier AI labs run before shipping. The company is SOC 2 Type 2 and Cyber Essentials certified.
image: https://cdn.prod.website-files.com/6614467b00e631b0f073e2b7/66886e33ca0b8f284d3b3b40_ca18847e7b3f6e2e7038dac7bd3846ce_Gray%20Swan%3DWhite%20Horizontal.svg
layout: provider
modified: '2026-07-19'
name: Gray Swan
nav: Providers
network: true
overview: 'Gray Swan publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Activity API, Cygnal API, and Policies API. Tagged areas include Company, Artificial Intelligence, AI Security, LLM Security, and Guardrails.


  The Gray Swan catalog on APIs.io includes 1 Spectral governance ruleset.


  Gray Swan''s developer surface includes documentation, API reference, quickstart, signup flow, engineering blog, authentication, and 26 more developer resources.'
random_paper: 1
rate_limits:
- limit_count: 0
  name: Gray Swan Rate Limits
  slug: gray-swan-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Gray Swan API Rules
  rule_count: 46
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 10
  slug: gray-swan-rules
score:
  band: developing
  composite: 47.6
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
    base: 45.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.61
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 60.6
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 47.6
  provenance:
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
screenshot: https://apis.io/screenshots/gray-swan/gray-swan-2026-07-25T220255.png
security:
- kind: authentication
  name: Gray Swan Authentication
  slug: gray-swan-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Gray Swan Domain Security
  slug: gray-swan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gray Swan Vulnerability Disclosure
  slug: gray-swan-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Gray Swan Trust Center
  slug: gray-swan-trust-center
  summary_line: SOC 2 Type 2, Cyber Essentials
skill_count: 2
skills:
- name: gray-swan-manage-policies
  slug: gray-swan-manage-policies
  url: https://artifacts.apis.io/gray-swan/skills/gray-swan-manage-policies.md
- name: gray-swan-secure-completions
  slug: gray-swan-secure-completions
  url: https://artifacts.apis.io/gray-swan/skills/gray-swan-secure-completions.md
slug: gray-swan
tags:
- Company
- Artificial Intelligence
- AI Security
- LLM Security
- Guardrails
- Red Teaming
- AI Governance
- Prompt Injection
- Model Safety
- API Security
website: https://www.grayswan.ai/
---
