---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    cli: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: All-In-One Equipment Rental Software platform offering inventory, booking, dispatch, and management features.
  name: Quipli API
  slug: quipli-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/quipli/plans/quipli-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quipli-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/quipli/llms/quipli-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quipli-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dev.quipli.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dev.quipli.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.quipli.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://sandbox.quipli.com/user/login
- group: company
  title: ''
  type: Blog
  url: https://www.quipli.com/resources/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.quipli.com/
- group: other
  href: https://artifacts.apis.io/quipli/hosts/quipli-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/quipli-hosts.yml
- group: other
  href: https://artifacts.apis.io/quipli/vendors/quipli-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/quipli-vendors.yml
- group: auth
  href: https://artifacts.apis.io/quipli/security/quipli-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quipli-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quipli.com
coverage:
  checked: '2026-12-21'
  detail: Developer portal at https://dev.quipli.com/ provides documentation but no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://dev.quipli.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Quipli provides an all‑in‑one equipment rental software platform that helps businesses grow faster and manage inventory, bookings, dispatch, and overall rental operations more efficiently. The solution offers tools for equipment tracking, reservation management, analytics, and integration with third‑party services, aiming to streamline rental workflows and improve customer experiences.
image: https://www.quipli.com/images/site/homepage-share.png
layout: provider
modified: '2026-12-20'
name: Quipli
nav: Providers
network: true
overview: 'Quipli is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Equipment Rental, Software-as-a-Service, Inventory, and Booking.


  Quipli''s developer surface includes pricing, engineering blog, documentation, and 9 more developer resources.'
plans:
- name: Quipli Plans Pricing
  plan_count: 2
  slug: quipli-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.45
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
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
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Quipli Domain Security
  slug: quipli-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quipli
tags:
- Company
- Equipment Rental
- Software-as-a-Service
- Inventory
- Booking
- Dispatch
website: https://quipli.com
---
