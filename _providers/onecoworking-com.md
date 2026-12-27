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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/onecoworking-com/plans/onecoworking-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onecoworking-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/onecoworking-com/llms/onecoworking-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onecoworking-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/onecoworking-com/well-known/onecoworking-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onecoworking-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/onecoworking-com/hosts/onecoworking-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onecoworking-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/onecoworking-com/vendors/onecoworking-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onecoworking-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.onecoworking.com/help/pricing-and-vat
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/onecoworking
- group: auth
  href: https://artifacts.apis.io/onecoworking-com/security/onecoworking-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onecoworking-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onecoworking.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://application.onecoworking.com/api/mcp
  - status: null
    url: https://www.onecoworking.com/api/mcp
  - status: 200
    url: https://onecoworking.com/
  reason: no-developer-program
  state: none
created: '2026-11-19'
description: One Coworking is a coworking marketplace and office broker for teams across Europe, offering access to over 3,300 coworking spaces, instant day passes, and a free office shortlist within 24 hours. It connects users with flexible workspaces and provides tools for finding and comparing offices.
image: https://www.onecoworking.com/api/og?title=One+Coworking&subtitle=Find+%26+compare+flexible+workspaces+across+Europe+%E2%80%94+free+for+you
layout: provider
modified: '2026-11-19'
name: One Coworking
nav: Providers
network: true
overview: 'One Coworking is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Office Matching, Coworking Spaces, Private Offices, Meeting Rooms, and Day Passes.


  One Coworking''s developer surface includes pricing and 8 more developer resources.'
plans:
- name: One Coworking Plans Pricing
  plan_count: 3
  slug: onecoworking-com-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 14.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.26
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: One Coworking Domain Security
  slug: onecoworking-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onecoworking-com
tags:
- Office Matching
- Coworking Spaces
- Private Offices
- Meeting Rooms
- Day Passes
- Flexible Workspace
- Real Estate Services
website: https://onecoworking.com/
---
