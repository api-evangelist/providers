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
- description: API documented at the developer portal and docs site, but no machine-readable contract found.
  name: Trax Platform API
  slug: trax-platform-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/trax-co/hosts/trax-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trax-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/trax-co/vendors/trax-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trax-co-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.trax.co/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trax.co/tos
- group: operate
  title: ''
  type: Roadmap
  url: https://www.trax.co/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trax.co/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.trax.co/press
- group: other
  title: ''
  type: Leadership
  url: https://www.trax.co/team
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.trax.co/roadmaps/quickstart.html
- group: docs
  title: ''
  type: Documentation
  url: https://dev.trax.co/
- group: auth
  href: https://artifacts.apis.io/trax-co/security/trax-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trax-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trax.co
coverage:
  checked: '2026-12-15'
  detail: Docs are served as JavaScript-rendered pages, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.trax.co/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: 'Trax Co is a company surfaced via the API Evangelist harvest backlog (source: secondary-market-caplight) and added to the network as a stub for full-pipeline profiling.'
image: http://static1.squarespace.com/static/60d3286ff8d326205648e306/t/6994a97085d6ff6deb3e5356/1785856742236/Untitled+design+%287%29.png?format=1500w
layout: provider
modified: '2026-12-14'
name: Trax Co
nav: Providers
network: true
overview: 'Trax Co is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Government, Industry, Building Regulations, Code Search, and Plan Review.


  Trax Co''s developer surface includes pricing, getting-started guide, documentation, and 9 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 13.3
      score: 11.1
      weight: 0.15
    base: 14.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.33
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 51.8
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trax Co Domain Security
  slug: trax-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trax-co
tags:
- Government
- Industry
- Building Regulations
- Code Search
- Plan Review
- Compliance
website: https://trax.co
---
