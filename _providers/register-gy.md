---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Register.gy Agentic Access
  operation_count: 13
  slug: register-gy-agentic-access
  summary_line: 13 operations · 4 acting
api_count: 1
apis:
- baseURL: https://register.gy/wp-json/rgy/v1
  baseurl_source: declared
  description: Manage .gy domain records via Register.gy API
  name: Register.gy API
  slug: registergy-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/register-gy/agentic-access/register-gy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/register-gy-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/register-gy/plans/register-gy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/register-gy-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/register-gy/rules/register-gy-rules.yml
  title: ''
  type: Spectral
  url: rules/register-gy-rules.yml
- group: agent
  href: https://artifacts.apis.io/register-gy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/register-gy/errors/register-gy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/register-gy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/register-gy/conformance/register-gy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/register-gy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/register-gy/llms/register-gy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/register-gy-llms.txt
- group: agent
  href: https://artifacts.apis.io/register-gy/well-known/register-gy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/register-gy-well-known.yml
- group: other
  href: https://artifacts.apis.io/register-gy/hosts/register-gy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/register-gy-hosts.yml
- group: other
  href: https://artifacts.apis.io/register-gy/vendors/register-gy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/register-gy-vendors.yml
- group: auth
  href: https://artifacts.apis.io/register-gy/scopes/register-gy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/register-gy-scopes.yml
- group: auth
  href: https://artifacts.apis.io/register-gy/authentication/register-gy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/register-gy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/register-gy/security/register-gy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/register-gy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://register.gy/
- group: docs
  title: ''
  type: Documentation
  url: https://register.gy/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://register.gy/gy-domain-pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://register.gy/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://register.gy/contact-support/
created: '2026-11-22'
description: Register.gy is an accredited .gy registrar that sells Guyana domain names (.gy, .co.gy, .com.gy, .net.gy, .org.gy) to individuals and businesses worldwide. It offers registration, renewal, free DNS, one‑click connection to website builders and AI assistants, and support from staff in Guyana. Payments can be made by credit card (USD) via Stripe or by local Mobile Money (GYD).
image: https://register.gy/wp-content/uploads/2026/10/og-register-gy.jpg
layout: provider
modified: '2026-11-22'
name: Register.gy
nav: Providers
network: true
overview: 'Register.gy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Domain Registration, DNS, and Customer Service.


  The Register.gy catalog on APIs.io includes 1 Spectral governance ruleset.


  Register.gy''s developer surface includes authentication, documentation, pricing, support, and 14 more developer resources.'
plans:
- name: Register.gy Plans Pricing
  plan_count: 2
  slug: register-gy-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Register.gy API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: register-gy-rules
scopes:
- name: Register.gy Scopes
  scope_count: 2
  slug: register-gy-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.66
  coverage:
    artifact_dirs: 19
    catalog_earned: 44.5
    catalog_earned_first_party: 8.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 44.1
    developer_ergonomics: 31.9
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Register.gy Authentication
  slug: register-gy-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Register.gy Domain Security
  slug: register-gy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: register-gy
tags:
- Domain Registration
- DNS
- Customer Service
website: https://register.gy/
---
