---
access_model:
  confidence: high
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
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
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/casthost-net/plans/casthost-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/casthost-net-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/casthost-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/casthost-net/llms/casthost-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/casthost-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/casthost-net/well-known/casthost-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/casthost-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/casthost-net/hosts/casthost-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/casthost-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/casthost-net/vendors/casthost-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/casthost-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.casthost.net/terms_and_conditions.php
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.casthost.net/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.casthost.net/privacy.php
- group: commercial
  title: ''
  type: Pricing
  url: https://www.casthost.net/pricing.php
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.casthost.net/
- group: company
  title: ''
  type: Blog
  url: https://www.casthost.net/blog/
- group: auth
  href: https://artifacts.apis.io/casthost-net/security/casthost-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/casthost-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://casthost.net/
- group: commercial
  href: https://artifacts.apis.io/casthost-net/terms/casthost-net-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/casthost-net-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/casthost-net/privacy/casthost-net-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/casthost-net-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/casthost-net/eligibility/casthost-net-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/casthost-net-eligibility.yml
coverage:
  checked: '2026-11-04'
  detail: The provider's developer portal only offers login pages and no public OpenAPI or other machine‑readable specifications.
  evidence:
  - status: 200
    url: https://api.casthost.net/openapi.json
  reason: partner-login
  state: gated
created: '2026-11-04'
description: CastHost provides paid Shoutcast and Icecast internet radio hosting, with a 7-day free trial, round-the-clock ticket support (phone and live chat during limited hours), and cPanel web hosting. It also offers a branded mobile app add-on for radio stations, serving customers worldwide from its Canadian base.
image: https://www.casthost.net/images/newbanners/home-slide-stream.webp
layout: provider
modified: '2026-11-04'
name: CastHost
nav: Providers
network: true
overview: 'CastHost is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Internet Radio, Hosting, Shoutcast, Icecast, and cPanel.


  CastHost''s developer surface includes signup flow, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: CastHost Plans Pricing
  plan_count: 18
  slug: casthost-net-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: CastHost Rate Limits
  slug: casthost-net-rate-limits
scopes:
- name: CastHost Scopes
  scope_count: 64
  slug: casthost-net-scopes
  summary_line: 64 scopes
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 25.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.16
  coverage:
    artifact_dirs: 21
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.2
  provenance:
    conformance: first-party
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CastHost Authentication
  slug: casthost-net-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CastHost Domain Security
  slug: casthost-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: casthost-net
tags:
- Internet Radio
- Hosting
- Shoutcast
- Icecast
- cPanel
website: https://casthost.net/
---
