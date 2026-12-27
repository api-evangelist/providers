---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/sweetspot/plans/sweetspot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sweetspot-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sweetspot/well-known/sweetspot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sweetspot-well-known.yml
- group: other
  href: https://artifacts.apis.io/sweetspot/hosts/sweetspot-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sweetspot-hosts.yml
- group: other
  href: https://artifacts.apis.io/sweetspot/vendors/sweetspot-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sweetspot-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sweetspot.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sweetspot.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://sweetspot.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.sweetspot.com/auth/login
- group: company
  title: ''
  type: Blog
  url: https://sweetspot.com/blog/
- group: auth
  href: https://artifacts.apis.io/sweetspot/security/sweetspot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sweetspot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sweetspot.com
coverage:
  checked: '2026-12-22'
  detail: Sweetspot provides an email marketing service but offers no public developer API documentation.
  evidence:
  - status: 200
    url: https://sweetspot.com
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: Sweetspot is an email marketing platform designed for membership organizations and nonprofits. It provides tools for creating, designing, and sending on‑brand email campaigns, leveraging AI to draft subject lines and copy. The service integrates with existing donor management systems or CRMs, offering brand kits, deliverability tools, and fast setup without complex technical requirements. Sweetspot aims to help small teams achieve effective email marketing without the bloat of larger platforms.
image: https://sweetspot.com/wp-content/uploads/2026/11/sweetspot-homepage-social-1200x630-1.jpg
layout: provider
modified: '2026-12-22'
name: Sweetspot
nav: Providers
network: true
overview: 'Sweetspot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Email Marketing, Membership Organizations, Non-Profit, Artificial Intelligence, and Brand Kit.


  Sweetspot''s developer surface includes pricing, engineering blog, and 9 more developer resources.'
plans:
- name: Sweetspot Plans Pricing
  plan_count: 4
  slug: sweetspot-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 17.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.47
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sweetspot Domain Security
  slug: sweetspot-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sweetspot
tags:
- Email Marketing
- Membership Organizations
- Non-Profit
- Artificial Intelligence
- Brand Kit
- Small Teams
website: https://sweetspot.com
---
