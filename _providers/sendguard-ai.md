---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    dynamic_client_registration: documented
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
  score: 37.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: SendGuard Agentic Access
  operation_count: 9
  slug: sendguard-ai-agentic-access
  summary_line: 9 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.sendguard.ai
  baseurl_source: declared
  description: The Agent signup API from SendGuard — 2 operation(s) for agent signup.
  name: SendGuard Agent signup API
  slug: sendguard-ai-agent-signup-api
- baseURL: https://api.sendguard.ai
  baseurl_source: declared
  description: The Billing API from SendGuard — 5 operation(s) for billing.
  name: SendGuard Billing API
  slug: sendguard-ai-billing-api
- baseURL: https://api.sendguard.ai
  baseurl_source: declared
  description: The Preflight API from SendGuard — 1 operation(s) for preflight.
  name: SendGuard Preflight API
  slug: sendguard-ai-preflight-api
- baseURL: https://api.sendguard.ai
  baseurl_source: declared
  description: The Verification API from SendGuard — 1 operation(s) for verification.
  name: SendGuard Verification API
  slug: sendguard-ai-verification-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/sendguard-ai/capabilities/sendguard-ai-capability-edges.yml
  title: SendGuard Business Capability Map
  type: CapabilityMap
  url: capabilities/sendguard-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sendguard-ai/agentic-access/sendguard-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sendguard-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sendguard-ai/rate-limits/sendguard-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sendguard-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sendguard-ai/plans/sendguard-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sendguard-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sendguard-ai/rules/sendguard-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/sendguard-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/sendguard-ai/json-ld/sendguard-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sendguard-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/sendguard-ai/vocabulary/sendguard-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sendguard-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sendguard-ai/data-model/sendguard-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sendguard-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/sendguard-ai/conventions/sendguard-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sendguard-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/sendguard-ai/conventions/sendguard-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sendguard-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sendguard-ai/authentication/sendguard-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sendguard-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/sendguard-ai/errors/sendguard-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sendguard-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sendguard-ai/conformance/sendguard-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sendguard-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sendguard-ai/llms/sendguard-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendguard-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/sendguard-ai/hosts/sendguard-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sendguard-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/sendguard-ai/vendors/sendguard-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sendguard-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://sendguard.ai/security/
- group: start
  title: ''
  type: Login
  url: https://app.sendguard.ai/login
- group: auth
  href: https://artifacts.apis.io/sendguard-ai/security/sendguard-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendguard-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sendguard.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://sendguard.ai/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://sendguard.ai/pricing/
- group: company
  title: ''
  type: Blog
  url: https://sendguard.ai/blog/
- group: operate
  title: ''
  type: Support
  url: https://sendguard.ai/faq/
created: '2026-11-24'
description: SendGuard provides a pre‑send decision API for AI agents and automated email workflows. It evaluates recipient risk, sender reputation, message content and policy context, returning allow, delay, approval‑required or block decisions. The service is hosted, does not send email itself, and offers transparent reason codes and billing details for each decision. Designed for autonomous outbound AI agents, it supports use‑cases like sales outreach, self‑hosted workflows, healthcare and recruiting communications.
image: https://sendguard.ai/og-image.svg
json_schemas:
- name: PreflightRequest
  property_count: 8
  slug: sendguard-ai-preflight-request
- name: PreflightResult
  property_count: 11
  slug: sendguard-ai-preflight-result
- name: Scope
  property_count: 0
  slug: sendguard-ai-scope
- name: TopUpPackage
  property_count: 8
  slug: sendguard-ai-top-up-package
jsonld:
- class_count: 8
  name: Sendguard Ai Context
  property_count: 41
  slug: sendguard-ai-context
layout: provider
modified: '2026-11-24'
name: SendGuard
nav: Providers
network: true
overview: 'SendGuard publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Agent signup API, Billing API, Preflight API, and 1 more. Tagged areas include Company, Artificial Intelligence, Email, Pre‑send, and Decisions.


  The SendGuard catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SendGuard''s developer surface includes authentication, documentation, pricing, engineering blog, support, and 19 more developer resources.'
plans:
- name: SendGuard Plans Pricing
  plan_count: 5
  slug: sendguard-ai-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 4
  name: SendGuard Rate Limits
  slug: sendguard-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: SendGuard API Rules
  rule_count: 53
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 2
  slug: sendguard-ai-rules
score:
  band: developing
  composite: 47.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.19
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 72.9
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SendGuard Authentication
  slug: sendguard-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SendGuard Domain Security
  slug: sendguard-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sendguard-ai
tags:
- Company
- Artificial Intelligence
- Email
- Pre‑send
- Decisions
website: https://sendguard.ai/
---
