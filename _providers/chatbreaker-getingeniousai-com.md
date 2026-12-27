---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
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
    operation_distinctiveness: false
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
  score: 17.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: ChatBreaker (Ingenious AI) Agentic Access
  operation_count: 12
  slug: chatbreaker-getingeniousai-com-agentic-access
  summary_line: 12 operations · 2 acting
api_count: 1
apis:
- baseURL: https://chatbreaker.getingeniousai.com
  baseurl_source: declared
  description: ChatBreaker API for submitting red-team probes against an AI chatbot and reading account usage and service health, authenticated with an API key.
  name: ChatBreaker API
  slug: chatbreaker-api
- description: ADMT service API.
  name: ADMT API
  slug: admt-api
- description: AgentBlock service API.
  name: AgentBlock API
  slug: agentblock-api
- description: AgentGate service API.
  name: AgentGate API
  slug: agentgate-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/chatbreaker-getingeniousai-com/agentic-access/chatbreaker-getingeniousai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chatbreaker-getingeniousai-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/chatbreaker-getingeniousai-com/plans/chatbreaker-getingeniousai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chatbreaker-getingeniousai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chatbreaker-getingeniousai-com/rules/chatbreaker-getingeniousai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/chatbreaker-getingeniousai-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/chatbreaker-getingeniousai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chatbreaker-getingeniousai-com/errors/chatbreaker-getingeniousai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chatbreaker-getingeniousai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chatbreaker-getingeniousai-com/conformance/chatbreaker-getingeniousai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chatbreaker-getingeniousai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chatbreaker-getingeniousai-com/llms/chatbreaker-getingeniousai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chatbreaker-getingeniousai-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/chatbreaker-getingeniousai-com/well-known/chatbreaker-getingeniousai-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chatbreaker-getingeniousai-com-security.txt
- group: auth
  href: https://artifacts.apis.io/chatbreaker-getingeniousai-com/well-known/chatbreaker-getingeniousai-com-breachhunter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chatbreaker-getingeniousai-com-breachhunter-security.txt
- group: auth
  href: https://artifacts.apis.io/chatbreaker-getingeniousai-com/well-known/chatbreaker-getingeniousai-com-authgateway-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chatbreaker-getingeniousai-com-authgateway-security.txt
- group: agent
  href: https://artifacts.apis.io/chatbreaker-getingeniousai-com/well-known/chatbreaker-getingeniousai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chatbreaker-getingeniousai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/chatbreaker-getingeniousai-com/hosts/chatbreaker-getingeniousai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chatbreaker-getingeniousai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/chatbreaker-getingeniousai-com/vendors/chatbreaker-getingeniousai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chatbreaker-getingeniousai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chatbreaker.getingeniousai.com/terms
- group: auth
  title: ''
  type: Security
  url: https://chatbreaker.getingeniousai.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chatbreaker.getingeniousai.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://chatbreaker.getingeniousai.com/pricing
- group: start
  title: ''
  type: Login
  url: https://chatbreaker.getingeniousai.com/login
- group: company
  title: ''
  type: Blog
  url: https://chatbreaker.getingeniousai.com/blog
- group: auth
  href: https://artifacts.apis.io/chatbreaker-getingeniousai-com/authentication/chatbreaker-getingeniousai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chatbreaker-getingeniousai-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chatbreaker-getingeniousai-com/security/chatbreaker-getingeniousai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chatbreaker-getingeniousai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chatbreaker-getingeniousai-com/security/chatbreaker-getingeniousai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chatbreaker-getingeniousai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chatbreaker.getingeniousai.com
- group: docs
  title: ''
  type: Documentation
  url: https://chatbreaker.getingeniousai.com/openapi.json
created: '2026-11-17'
description: ChatBreaker, built by Ingenious AI, offers a comprehensive red‑team testing platform for AI chatbots. It provides over 40 attack techniques—including jailbreak, prompt‑injection, and business‑logic attacks—delivered through an automated sandbox environment. Enterprises can evaluate guardrails, obtain a guardrail score, and receive detailed remediation guidance to secure conversational agents against adversarial prompts. The service targets developers and security teams aiming to protect chatbot interactions from malicious inputs and ensure robust safety measures across deployments.
image: https://chatbreaker.getingeniousai.com/static/hub-master.jpg
layout: provider
modified: '2026-12-04'
name: ChatBreaker (Ingenious AI)
nav: Providers
network: true
overview: 'ChatBreaker (Ingenious AI) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including ChatBreaker API, and 3 more. Tagged areas include AI Red Teaming, Chatbot Security, Penetration Testing, Automated Testing, and Security Score.


  The ChatBreaker (Ingenious AI) catalog on APIs.io includes 1 Spectral governance ruleset.


  ChatBreaker (Ingenious AI)''s developer surface includes pricing, engineering blog, authentication, documentation, and 20 more developer resources.'
plans:
- name: ChatBreaker (Ingenious AI) Plans Pricing
  plan_count: 3
  slug: chatbreaker-getingeniousai-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: ChatBreaker (Ingenious AI) API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: chatbreaker-getingeniousai-com-rules
score:
  band: developing
  composite: 43.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.59
  coverage:
    artifact_dirs: 21
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 48.9
    developer_ergonomics: 25.0
    discoverability: 91.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/chatbreaker-getingeniousai-com/chatbreaker-getingeniousai-com-2026-12-08T195839.png
security:
- kind: authentication
  name: ChatBreaker (Ingenious AI) Authentication
  slug: chatbreaker-getingeniousai-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: ChatBreaker (Ingenious AI) Domain Security
  slug: chatbreaker-getingeniousai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ChatBreaker (Ingenious AI) Vulnerability Disclosure
  slug: chatbreaker-getingeniousai-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: chatbreaker-getingeniousai-com-fetch-account-usage
  slug: chatbreaker-getingeniousai-com-fetch-account-usage
  url: https://artifacts.apis.io/chatbreaker-getingeniousai-com/skills/chatbreaker-getingeniousai-com-fetch-account-usage.md
slug: chatbreaker-getingeniousai-com
tags:
- AI Red Teaming
- Chatbot Security
- Penetration Testing
- Automated Testing
- Security Score
- Canary Trap
website: https://chatbreaker.getingeniousai.com
---
