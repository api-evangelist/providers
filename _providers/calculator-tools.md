---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
  score: 16.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Calculator Tools Agentic Access
  operation_count: 5
  slug: calculator-tools-agentic-access
  summary_line: 5 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.calculator.tools/
  baseurl_source: declared
  description: The Openai API from Calculator Tools — 5 operation(s) for openai.
  name: Calculator Tools Openai API
  slug: calculator-tools-openai-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/calculator-tools/agentic-access/calculator-tools-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/calculator-tools-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/calculator-tools/rules/calculator-tools-rules.yml
  title: ''
  type: Spectral
  url: rules/calculator-tools-rules.yml
- group: design
  href: https://artifacts.apis.io/calculator-tools/conformance/calculator-tools-conformance.yml
  title: ''
  type: Conformance
  url: conformance/calculator-tools-conformance.yml
- group: agent
  href: https://artifacts.apis.io/calculator-tools/llms/calculator-tools-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/calculator-tools-llms.txt
- group: agent
  href: https://artifacts.apis.io/calculator-tools/well-known/calculator-tools-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/calculator-tools-well-known.yml
- group: other
  href: https://artifacts.apis.io/calculator-tools/hosts/calculator-tools-hosts.yml
  title: ''
  type: Hosts
  url: hosts/calculator-tools-hosts.yml
- group: other
  href: https://artifacts.apis.io/calculator-tools/vendors/calculator-tools-vendors.yml
  title: ''
  type: Vendors
  url: vendors/calculator-tools-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://calculator.tools/user/login/
- group: auth
  href: https://artifacts.apis.io/calculator-tools/security/calculator-tools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calculator-tools-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://calculator.tools/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://calculator.tools/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://calculator.tools/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/calculator-tools/terms/calculator-tools-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/calculator-tools-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/calculator-tools/privacy/calculator-tools-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/calculator-tools-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/calculator-tools/eligibility/calculator-tools-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/calculator-tools-eligibility.yml
created: '2026-11-03'
description: Calculator Tools provides an AI-powered no‑code platform that lets users instantly create apps, calculators, websites, tools, or games. By describing what they want in natural language, the AI generates fully functional code and deploys it online for free, enabling rapid prototyping and sharing with friends. The service emphasizes ease of use, instant results, and a wide range of possible creations, positioning itself as a versatile tool for developers and non‑technical creators alike.
image: https://calculator.tools/images/og-image.png
layout: provider
modified: '2026-11-03'
name: Calculator Tools
nav: Providers
network: true
overview: 'Calculator Tools publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Openai API. Tagged areas include Artificial Intelligence, No-Code, Platform, Calculator, and Tools.


  The Calculator Tools catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Calculator Tools API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: calculator-tools-rules
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 15.1
      score: 11.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.93
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 44.7
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/calculator-tools/calculator-tools-2026-12-08T195159.png
security:
- kind: domain-security
  name: Calculator Tools Domain Security
  slug: calculator-tools-domain-security
  summary_line: TLSv1.3
slug: calculator-tools
tags:
- Artificial Intelligence
- No-Code
- Platform
- Calculator
- Tools
- Automation
website: https://calculator.tools/
---
