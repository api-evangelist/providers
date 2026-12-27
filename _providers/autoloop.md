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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/autoloop/well-known/autoloop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autoloop-well-known.yml
- group: other
  href: https://artifacts.apis.io/autoloop/hosts/autoloop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autoloop-hosts.yml
- group: other
  href: https://artifacts.apis.io/autoloop/vendors/autoloop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autoloop-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.affinitiv.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.affinitiv.com/privacypolicy/
- group: other
  title: ''
  type: Leadership
  url: https://www.affinitiv.com/team/taz/
- group: company
  title: ''
  type: Blog
  url: https://www.affinitiv.com/blog/
- group: auth
  href: https://artifacts.apis.io/autoloop/security/autoloop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autoloop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://affinitiv.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://affinitiv.com/
  reason: no-developer-program
  state: none
created: '2026-11-16'
description: AutoLoop provides a suite of automotive dealership solutions, including sales conversion, marketing automation, customer communication, and service scheduling. Their platform integrates tools for quote generation, trade‑in valuation, digital advertising, and AI‑driven customer engagement, aiming to streamline dealership operations and enhance the buyer experience across the automotive retail lifecycle.
image: https://www.affinitiv.com/wp-content/uploads/2024/06/Social-1.png
layout: provider
modified: '2026-11-16'
name: AutoLoop
nav: Providers
network: true
overview: 'AutoLoop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Dealership, Marketing, and Software-as-a-Service.


  AutoLoop''s developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.56
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/autoloop/autoloop-2026-12-08T193403.png
security:
- kind: domain-security
  name: AutoLoop Domain Security
  slug: autoloop-domain-security
  summary_line: TLSv1.3 · DMARC
slug: autoloop
tags:
- Company
- Automotive
- Dealership
- Marketing
- Software-as-a-Service
website: https://affinitiv.com/
---
