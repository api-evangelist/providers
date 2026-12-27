---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Aztra provides a project delivery operations platform with API access for integration.
  name: Aztra API
  slug: aztra-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/aztra-my/plans/aztra-my-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aztra-my-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/aztra-my/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/aztra-my/well-known/aztra-my-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aztra-my-well-known.yml
- group: other
  href: https://artifacts.apis.io/aztra-my/hosts/aztra-my-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aztra-my-hosts.yml
- group: other
  href: https://artifacts.apis.io/aztra-my/vendors/aztra-my-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aztra-my-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://aztra.my/sign-in
- group: docs
  title: ''
  type: APIReference
  url: https://aztra.my/docs/reference/faq
- group: auth
  href: https://artifacts.apis.io/aztra-my/security/aztra-my-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aztra-my-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aztra.my/
- group: docs
  title: ''
  type: Documentation
  url: https://aztra.my/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://aztra.my/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://aztra.my/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aztra.my/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aztra.my/privacy
- group: operate
  title: ''
  type: Support
  url: https://aztra.my/contact
- group: commercial
  href: https://artifacts.apis.io/aztra-my/terms/aztra-my-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aztra-my-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aztra-my/privacy/aztra-my-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aztra-my-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aztra-my/eligibility/aztra-my-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aztra-my-eligibility.yml
coverage:
  checked: '2026-11-02'
  detail: OAuth protected resource requires authentication for API access.
  evidence:
  - status: 200
    url: https://aztra.my/.well-known/oauth-protected-resource
  reason: auth-required
  state: gated
created: '2026-11-02'
description: Aztra is a Project Delivery Operations Platform that connects customer demand, engineering capacity, delivery progress, and cost, enabling delivery leaders to see risks, expenses, and impact, and to adjust plans before escalations occur. The platform supports capacity planning, risk management, and portfolio visibility for both agile and waterfall methodologies.
image: https://aztra.my/og-landing.png
layout: provider
modified: '2026-11-02'
name: Aztra
nav: Providers
network: true
overview: 'Aztra is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Project Delivery, Capacity-Planning, Risk Management, and Portfolio Management.


  Aztra''s developer surface includes API reference, documentation, getting-started guide, pricing, support, and 13 more developer resources.'
plans:
- name: Aztra Plans Pricing
  plan_count: 5
  slug: aztra-my-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Aztra Rate Limits
  slug: aztra-my-rate-limits
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 27.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.22
  coverage:
    artifact_dirs: 24
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 38.8
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.2
  provenance:
    conformance: unknown
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aztra-my/aztra-my-2026-12-08T193626.png
security:
- kind: authentication
  name: Aztra Authentication
  slug: aztra-my-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Aztra Domain Security
  slug: aztra-my-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aztra-my
tags:
- Project Delivery
- Capacity-Planning
- Risk Management
- Portfolio Management
website: https://aztra.my/
---
