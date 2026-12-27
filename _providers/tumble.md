---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/tumble/hosts/tumble-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tumble-hosts.yml
- group: other
  href: https://artifacts.apis.io/tumble/vendors/tumble-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tumble-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.tumble.to/
- group: auth
  href: https://artifacts.apis.io/tumble/security/tumble-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tumble-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tumble.to/
- group: operate
  title: ''
  type: Support
  url: https://www.tumble.to/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tumble.to/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tumble.to/eutos
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tumblelaundry
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/tumblelaundry
created: '2026-12-24'
description: Tumble is a San Francisco-based laundry technology company, founded in 2019, that runs a smart laundry platform for apartment and multifamily properties. Its connected, app-powered shared laundry rooms combine resident app control and payment, machine management, predictive maintenance, revenue sharing for property owners and real-time resident support. The company also runs Tumble Laundry (jointumble.com), a consumer laundry pickup and delivery service. Tumble is privately held and listed on Nasdaq Private Market; it publishes no public developer API or documentation.
image: https://www.tumble.to/_next/static/media/tumble-logo-lght.235f9eda.png
layout: provider
modified: '2026-12-24'
name: Tumble
nav: Providers
network: true
overview: 'Tumble is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Laundry, Smart Laundry, Multifamily, and PropTech.


  Tumble''s developer surface includes engineering blog, support, and 8 more developer resources.'
plans:
- name: Tumble Plans Pricing
  plan_count: 0
  slug: tumble-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Tumble Rate Limits
  slug: tumble-rate-limits
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.17
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tumble Domain Security
  slug: tumble-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tumble
tags:
- Company
- Laundry
- Smart Laundry
- Multifamily
- PropTech
- IoT
- Payments
- Private Company
website: https://www.tumble.to/
---
