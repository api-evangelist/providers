---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/wholesalepilot-com/plans/wholesalepilot-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wholesalepilot-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wholesalepilot-com/conformance/wholesalepilot-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wholesalepilot-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wholesalepilot-com/well-known/wholesalepilot-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wholesalepilot-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wholesalepilot-com/hosts/wholesalepilot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wholesalepilot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wholesalepilot-com/vendors/wholesalepilot-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wholesalepilot-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://wholesalepilot.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://wholesalepilot.com/blog/new-vendor-setup-form
- group: auth
  href: https://artifacts.apis.io/wholesalepilot-com/security/wholesalepilot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wholesalepilot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wholesalepilot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://wholesalepilot.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://wholesalepilot.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://wholesalepilot.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wholesalepilot.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wholesalepilot.com/legal/privacy
coverage:
  checked: '2026-11-28'
  detail: No machine‑readable API contract (OpenAPI/GraphQL/AsyncAPI) was found despite public documentation pages.
  evidence:
  - status: 200
    url: https://wholesalepilot.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: WholesalePilot is a B2B outreach platform that helps brands find wholesale buyers and distributors. It provides a dashboard to automate outreach, manage replies, and verify contacts. The service targets manufacturers and brands looking to expand into wholesale channels without hiring sales teams.
image: https://wholesalepilot.com/opengraph-image?a2573018ac80f748
layout: provider
modified: '2026-11-28'
name: WholesalePilot
nav: Providers
network: true
overview: 'WholesalePilot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Wholesale, B2B Outreach, and Retail Distribution.


  WholesalePilot''s developer surface includes getting-started guide, documentation, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: WholesalePilot Plans Pricing
  plan_count: 5
  slug: wholesalepilot-com-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 23.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.99
  coverage:
    artifact_dirs: 10
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WholesalePilot Domain Security
  slug: wholesalepilot-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wholesalepilot-com
tags:
- Wholesale
- B2B Outreach
- Retail Distribution
website: https://wholesalepilot.com/
---
