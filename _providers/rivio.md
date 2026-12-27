---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Rivio provides an AI‑powered execution layer for procurement, exposing endpoints for sourcing, supplier management, and spend analytics.
  name: Rivio API
  slug: rivio-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/rivio/llms/rivio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rivio-llms.txt
- group: other
  href: https://artifacts.apis.io/rivio/hosts/rivio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rivio-hosts.yml
- group: other
  href: https://artifacts.apis.io/rivio/vendors/rivio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rivio-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rivio/security/rivio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rivio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rivio/security/rivio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rivio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rivio.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.rivio.ai/resources/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.rivio.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rivio.ai/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.rivio.ai/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rivio.ai/terms
- group: commercial
  href: https://artifacts.apis.io/rivio/terms/rivio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rivio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rivio/privacy/rivio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rivio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rivio/eligibility/rivio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rivio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rivio/ai-preferences/rivio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rivio-ai-preferences.yml
coverage:
  checked: '2026-10-29'
  detail: API documentation endpoints return 403 Missing Authentication Token, indicating the reference is behind a customer login.
  evidence:
  - status: 403
    url: https://api.rivio.ai/docs
  reason: customer-only-docs
  state: gated
created: '2026-10-29'
description: Rivio provides an AI‑powered execution layer for procurement, helping enterprises automate sourcing, supplier management, and spend analytics. The platform combines machine‑learning insights with workflow automation to streamline purchasing decisions, reduce costs, and improve compliance across the supply chain. Backed by Gradient Ventures, Rivio targets B2B SaaS markets and integrates with ERP and finance systems.
image: https://www.rivio.ai/rivio-logo.png
layout: provider
modified: '2026-10-29'
name: Rivio
nav: Providers
network: true
overview: 'Rivio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Procurement, Software-as-a-Service, and B2B.


  Rivio''s developer surface includes engineering blog, signup flow, and 13 more developer resources.'
plans:
- name: Rivio Plans Pricing
  plan_count: 0
  slug: rivio-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Rivio Rate Limits
  slug: rivio-rate-limits
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 16.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.99
  coverage:
    artifact_dirs: 28
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rivio/rivio-2026-11-03T142337.png
security:
- kind: authentication
  name: Rivio Authentication
  slug: rivio-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Rivio Domain Security
  slug: rivio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rivio Vulnerability Disclosure
  slug: rivio-vulnerability-disclosure
  summary_line: no policy recorded
slug: rivio
tags:
- Company
- Artificial Intelligence
- Procurement
- Software-as-a-Service
- B2B
- Automation
website: https://www.rivio.ai/
---
