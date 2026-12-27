---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Tre platform
  name: Tre API
  slug: tre-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/tre-app-com/plans/tre-app-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tre-app-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/tre-app-com/security/tre-app-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tre-app-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/tre-app-com/llms/tre-app-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tre-app-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tre-app-com/well-known/tre-app-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tre-app-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tre-app-com/hosts/tre-app-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tre-app-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tre-app-com/vendors/tre-app-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tre-app-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tre-app-com/security/tre-app-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tre-app-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tre-app-com/security/tre-app-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tre-app-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tre-app.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://tre-app.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tre-app.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tre-app.com/terms
coverage:
  checked: '2026-11-27'
  detail: API documentation redirects to a sign‑in page requiring authentication.
  evidence:
  - status: 307
    url: https://tre-app.com/api-docs
  reason: auth-required
  state: gated
created: '2026-11-26'
description: Tre provides a shared memory platform for agents and humans, allowing teams to keep context, sources, and results in one place. It offers a collaborative workspace where AI agents and users can pick up ongoing work, contribute insights, and maintain continuity across projects. The service emphasizes secure, organized storage of information and seamless handoff between participants.
layout: provider
modified: '2026-11-26'
name: Tre
nav: Providers
network: true
overview: 'Tre is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Shared Memory and AI Agents.


  Tre''s developer surface includes pricing and 11 more developer resources.'
plans:
- name: Tre Plans Pricing
  plan_count: 3
  slug: tre-app-com-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 16.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.48
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tre Domain Security
  slug: tre-app-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tre Vulnerability Disclosure
  slug: tre-app-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: tre-app-com
tags:
- Shared Memory
- AI Agents
website: https://tre-app.com/
---
