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
  href: https://artifacts.apis.io/nimtin-com/plans/nimtin-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nimtin-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/nimtin-com/well-known/nimtin-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nimtin-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nimtin-com/hosts/nimtin-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nimtin-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nimtin-com/vendors/nimtin-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nimtin-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nimtin-com/security/nimtin-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nimtin-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nimtin.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nimtin.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nimtin.com/terms
- group: other
  title: ''
  type: Accessibility
  url: https://www.nimtin.com/accessibility
- group: company
  title: ''
  type: About
  url: https://www.nimtin.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nimtin.com/pricing
coverage:
  checked: '2026-11-19'
  detail: Nimtin provides no public API documentation or developer program, only a pricing page.
  evidence:
  - status: 200
    url: https://www.nimtin.com/pricing
  reason: no-developer-program
  state: none
created: '2026-11-19'
description: Nimtin is a community-driven events platform that connects independent vendors, venues, and patrons. It enables creators to organize, collaborate, and host local events such as tea tastings, workshops, and private parties. The platform handles agreements, payments, and administration while emphasizing trust and data privacy. Nimtin does not sell user data and aims to build sustainable neighborhood economies.
image: https://www.nimtin.com/opengraph-image
layout: provider
modified: '2026-11-19'
name: Nimtin
nav: Providers
network: true
overview: 'Nimtin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Event, Community, Marketplace, Trust, and Privacy.


  Nimtin''s developer surface includes pricing and 10 more developer resources.'
plans:
- name: Nimtin Plans Pricing
  plan_count: 4
  slug: nimtin-com-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 15.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.22
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Nimtin Domain Security
  slug: nimtin-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nimtin-com
tags:
- Event
- Community
- Marketplace
- Trust
- Privacy
website: https://nimtin.com/
---
