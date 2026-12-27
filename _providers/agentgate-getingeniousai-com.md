---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: AgentGate (Ingenious AI) Agentic Access
  operation_count: 2
  slug: agentgate-getingeniousai-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://agentgate.getingeniousai.com/api/v1
  baseurl_source: declared
  description: 'Key-authenticated AgentGate REST API under /api/v1, documented by the provider-published OpenAPI contract: read the account behind an API key and its current usage. Send your key as Authorization: Bea'
  name: AgentGate API
  slug: agentgate-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/agentgate-getingeniousai-com/agentic-access/agentgate-getingeniousai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentgate-getingeniousai-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/agentgate-getingeniousai-com/rate-limits/agentgate-getingeniousai-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentgate-getingeniousai-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentgate-getingeniousai-com/plans/agentgate-getingeniousai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentgate-getingeniousai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentgate-getingeniousai-com/rules/agentgate-getingeniousai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/agentgate-getingeniousai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/agentgate-getingeniousai-com/errors/agentgate-getingeniousai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentgate-getingeniousai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentgate-getingeniousai-com/conformance/agentgate-getingeniousai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentgate-getingeniousai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentgate-getingeniousai-com/llms/agentgate-getingeniousai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentgate-getingeniousai-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/agentgate-getingeniousai-com/well-known/agentgate-getingeniousai-com-breachhunter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentgate-getingeniousai-com-breachhunter-security.txt
- group: auth
  href: https://artifacts.apis.io/agentgate-getingeniousai-com/well-known/agentgate-getingeniousai-com-authgateway-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentgate-getingeniousai-com-authgateway-security.txt
- group: agent
  href: https://artifacts.apis.io/agentgate-getingeniousai-com/well-known/agentgate-getingeniousai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentgate-getingeniousai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentgate-getingeniousai-com/hosts/agentgate-getingeniousai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentgate-getingeniousai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentgate-getingeniousai-com/vendors/agentgate-getingeniousai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentgate-getingeniousai-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://agentgate.getingeniousai.com/login
- group: auth
  href: https://artifacts.apis.io/agentgate-getingeniousai-com/authentication/agentgate-getingeniousai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentgate-getingeniousai-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/agentgate-getingeniousai-com/security/agentgate-getingeniousai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentgate-getingeniousai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentgate.getingeniousai.com
- group: docs
  title: ''
  type: Documentation
  url: https://agentgate.getingeniousai.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://agentgate.getingeniousai.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentgate.getingeniousai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentgate.getingeniousai.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://agentgate.getingeniousai.com/signup
created: '2026-11-17'
description: AgentGate, created by Ingenious AI, delivers a machine‑readable agent‑access policy framework that enables website owners to explicitly define which AI agents are permitted to interact with their sites, the specific actions those agents may perform, and the associated commercial terms such as pricing tiers and usage limits. The service includes a free policy generator, a validation tool, and paid subscription plans for bulk validation, hosted policy URLs, and enterprise‑grade governance features. By providing transparent, standardized policy documents, AgentGate helps organizations maintain compliance, protect user data, and foster trust in AI‑driven interactions across the web.
image: https://agentgate.getingeniousai.com/static/og-image.png
layout: provider
modified: '2026-12-04'
name: AgentGate (Ingenious AI)
nav: Providers
network: true
overview: 'AgentGate (Ingenious AI) publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: AgentGate API. Tagged areas include Company, Artificial Intelligence, Policy, Governance, and Software-as-a-Service.


  The AgentGate (Ingenious AI) catalog on APIs.io includes 1 Spectral governance ruleset.


  AgentGate (Ingenious AI)''s developer surface includes authentication, documentation, pricing, signup flow, and 17 more developer resources.'
plans:
- name: AgentGate (Ingenious AI) Plans Pricing
  plan_count: 2
  slug: agentgate-getingeniousai-com-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 2
  name: AgentGate (Ingenious AI) Rate Limits
  slug: agentgate-getingeniousai-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: AgentGate (Ingenious AI) API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: agentgate-getingeniousai-com-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 43.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.43
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.5
    catalog_earned_first_party: 16.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 20.9
    discoverability: 91.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/agentgate-getingeniousai-com/agentgate-getingeniousai-com-2026-12-08T091639.png
security:
- kind: authentication
  name: AgentGate (Ingenious AI) Authentication
  slug: agentgate-getingeniousai-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AgentGate (Ingenious AI) Domain Security
  slug: agentgate-getingeniousai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agentgate-getingeniousai-com
tags:
- Company
- Artificial Intelligence
- Policy
- Governance
- Software-as-a-Service
website: https://agentgate.getingeniousai.com
---
