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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 75
  human_in_the_loop: 1
  name: Rogue-Agent Defense (Ingenious AI) Agentic Access
  operation_count: 116
  slug: rogue-defense-getingeniousai-com-agentic-access
  summary_line: 116 operations · 75 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://rogue-defense.getingeniousai.com
  baseurl_source: declared
  description: Key-authenticated /v1 runtime-defense API for AI agents from Ingenious AI. It checks prompts, tool calls, completions and outbound traffic for prompt injection, instruction hijacking, data exfiltratio
  name: Rogue-Agent Defense API
  slug: rogue-defense-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/rogue-defense-getingeniousai-com/capabilities/rogue-defense-getingeniousai-com-capability-edges.yml
  title: Rogue-Agent Defense (Ingenious AI) Business Capability Map
  type: CapabilityMap
  url: capabilities/rogue-defense-getingeniousai-com-capability-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://rogue-defense.getingeniousai.com/docs
- group: agent
  href: https://artifacts.apis.io/rogue-defense-getingeniousai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/rogue-defense-getingeniousai-com/agentic-access/rogue-defense-getingeniousai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rogue-defense-getingeniousai-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rogue-defense-getingeniousai-com/plans/rogue-defense-getingeniousai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rogue-defense-getingeniousai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rogue-defense-getingeniousai-com/rules/rogue-defense-getingeniousai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rogue-defense-getingeniousai-com-rules.yml
- group: operate
  href: https://artifacts.apis.io/rogue-defense-getingeniousai-com/changelog/rogue-defense-getingeniousai-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rogue-defense-getingeniousai-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/rogue-defense-getingeniousai-com/errors/rogue-defense-getingeniousai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rogue-defense-getingeniousai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rogue-defense-getingeniousai-com/conformance/rogue-defense-getingeniousai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rogue-defense-getingeniousai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rogue-defense-getingeniousai-com/llms/rogue-defense-getingeniousai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rogue-defense-getingeniousai-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/rogue-defense-getingeniousai-com/well-known/rogue-defense-getingeniousai-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rogue-defense-getingeniousai-com-security.txt
- group: auth
  href: https://artifacts.apis.io/rogue-defense-getingeniousai-com/well-known/rogue-defense-getingeniousai-com-breachhunter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rogue-defense-getingeniousai-com-breachhunter-security.txt
- group: auth
  href: https://artifacts.apis.io/rogue-defense-getingeniousai-com/well-known/rogue-defense-getingeniousai-com-authgateway-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rogue-defense-getingeniousai-com-authgateway-security.txt
- group: agent
  href: https://artifacts.apis.io/rogue-defense-getingeniousai-com/well-known/rogue-defense-getingeniousai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rogue-defense-getingeniousai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rogue-defense-getingeniousai-com/hosts/rogue-defense-getingeniousai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rogue-defense-getingeniousai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rogue-defense-getingeniousai-com/vendors/rogue-defense-getingeniousai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rogue-defense-getingeniousai-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://rogue-defense.getingeniousai.com/security
- group: start
  title: ''
  type: Login
  url: https://rogue-defense.getingeniousai.com/login
- group: auth
  href: https://artifacts.apis.io/rogue-defense-getingeniousai-com/authentication/rogue-defense-getingeniousai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rogue-defense-getingeniousai-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rogue-defense-getingeniousai-com/security/rogue-defense-getingeniousai-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rogue-defense-getingeniousai-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rogue-defense-getingeniousai-com/security/rogue-defense-getingeniousai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rogue-defense-getingeniousai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rogue-defense-getingeniousai-com/security/rogue-defense-getingeniousai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rogue-defense-getingeniousai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rogue-defense.getingeniousai.com
- group: company
  title: ''
  type: Blog
  url: https://rogue-defense.getingeniousai.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://rogue-defense.getingeniousai.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rogue-defense.getingeniousai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rogue-defense.getingeniousai.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://rogue-defense.getingeniousai.com/status
- group: operate
  title: ''
  type: Changelog
  url: https://rogue-defense.getingeniousai.com/changelog
created: '2026-11-17'
description: Rogue-Agent Defense provides a comprehensive AI agent firewall that protects against prompt injection and other malicious behaviors. It offers real‑time shields, policy enforcement, canary tokens, and data exfiltration safeguards. The platform delivers multi‑layer interception for enterprise workloads, with both free and paid plans, and includes tools to stop rogue agents and secure AI runtimes across diverse environments.
image: https://rogue-defense.getingeniousai.com/static/hub-master.jpg
layout: provider
modified: '2026-12-04'
name: Rogue-Agent Defense (Ingenious AI)
nav: Providers
network: true
overview: 'Rogue-Agent Defense (Ingenious AI) publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Rogue-Agent Defense API. Tagged areas include AI Security, Runtime Defense, Prompt Injection, Tool Guardrails, and Data Protection.


  The Rogue-Agent Defense (Ingenious AI) catalog on APIs.io includes 1 Spectral governance ruleset.


  Rogue-Agent Defense (Ingenious AI)''s developer surface includes documentation, changelog, authentication, engineering blog, pricing, and 24 more developer resources.'
plans:
- name: Rogue-Agent Defense (Ingenious AI) Plans Pricing
  plan_count: 3
  slug: rogue-defense-getingeniousai-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Rogue-Agent Defense (Ingenious AI) API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: rogue-defense-getingeniousai-com-rules
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.67
  coverage:
    artifact_dirs: 23
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.8
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 48.0
    developer_ergonomics: 29.5
    discoverability: 96.4
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 36
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Rogue-Agent Defense (Ingenious AI) Authentication
  slug: rogue-defense-getingeniousai-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Rogue-Agent Defense (Ingenious AI) Domain Security
  slug: rogue-defense-getingeniousai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rogue-Agent Defense (Ingenious AI) Vulnerability Disclosure
  slug: rogue-defense-getingeniousai-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Rogue-Agent Defense (Ingenious AI) Trust Center
  slug: rogue-defense-getingeniousai-com-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: usage
  slug: rogue-defense-getingeniousai-com-usage
slug: rogue-defense-getingeniousai-com
tags:
- AI Security
- Runtime Defense
- Prompt Injection
- Tool Guardrails
- Data Protection
- Company
website: https://rogue-defense.getingeniousai.com
---
