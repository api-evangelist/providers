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
    error_semantics: false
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-20'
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
artifact_total: 13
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
- group: commercial
  title: ''
  type: Pricing
  url: https://www.promptarmor.com/pricing
- group: other
  href: https://artifacts.apis.io/prompt-armor/capabilities/prompt-armor-capability-edges.yml
  title: PromptArmor Business Capability Map
  type: CapabilityMap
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
description: PromptArmor (YC W24) is an LLM application security platform that detects and blocks enterprise-grade threats - indirect prompt injection, data exfiltration, phishing, and system manipulation - in production AI applications. A real-time detection API analyzes LLM inputs and outputs against a continuously updated set of threat detectors before a completion is acted on, returning a fast verdict (for example containsInjection) so applications can block or allow content.
finops:
- has_sources: true
  method: generated
  name: PromptArmor Finops
  primary_unit: ''
  service_category: Security
  slug: prompt-armor-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prompt-armor.png
layout: provider
modified: '2026-06-20'
name: PromptArmor
nav: Providers
network: true
overview: 'PromptArmor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Analyze API and Content Check API. Tagged areas include Artificial Intelligence, LLM, Security, Prompt Injection, and Threat Detection.


  The PromptArmor catalog on APIs.io includes 1 Spectral governance ruleset.


  PromptArmor''s developer surface includes pricing, authentication, documentation, and 9 more developer resources.'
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
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.44
  coverage:
    artifact_dirs: 14
    catalog_earned: 51.5
    catalog_earned_first_party: 8.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 54.7
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 33.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.42.1
  scored_at: '2026-12-20'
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
slug: prompt-armor
tags:
- Artificial Intelligence
- LLM
- Security
- Prompt Injection
- Threat Detection
website: https://www.promptarmor.com/
---
