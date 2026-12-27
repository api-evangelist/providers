---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: The Bible API offers free access to all Bible text data, with optional paid red‑letter data via API key.
  name: Red Letter Bible API
  slug: red-letter-bible-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/simplecohortllc-com/plans/simplecohortllc-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simplecohortllc-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/simplecohortllc-com/llms/simplecohortllc-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simplecohortllc-com-llms.txt
- group: other
  href: https://artifacts.apis.io/simplecohortllc-com/hosts/simplecohortllc-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simplecohortllc-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/simplecohortllc-com/vendors/simplecohortllc-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/simplecohortllc-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.simplecohortllc.com/snag/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.simplecohortllc.com/api-portal/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/seanrobenalt
- group: docs
  title: ''
  type: Documentation
  url: https://www.simplecohortllc.com/api-portal/docs
- group: auth
  href: https://artifacts.apis.io/simplecohortllc-com/security/simplecohortllc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplecohortllc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.simplecohortllc.com/
- group: company
  title: ''
  type: Blog
  url: https://www.simplecohortllc.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.simplecohortllc.com/support
- group: company
  title: ''
  type: About
  url: https://www.simplecohortllc.com/about
created: '2026-11-24'
description: Simple Cohort, LLC is a custom software and technology consulting practice based in Ann Arbor, Michigan. Founded by technologist, consultant, and investor Sean Robenalt, the company builds bespoke applications, AI automation solutions, and secure MCP servers for businesses. It also creates public apps such as Shepherd, With Fasting, and Snag, and provides capital to early‑stage biotech startups.
image: https://www.simplecohortllc.com/logo.png
layout: provider
modified: '2026-11-24'
name: Simple Cohort, LLC
nav: Providers
network: true
overview: 'Simple Cohort, LLC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software, Consulting, Artificial Intelligence, Custom Development, and Michigan.


  Simple Cohort, LLC''s developer surface includes pricing, documentation, engineering blog, support, and 9 more developer resources.'
plans:
- name: Simple Cohort, LLC Plans Pricing
  plan_count: 3
  slug: simplecohortllc-com-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 19.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.28
  coverage:
    artifact_dirs: 11
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Simple Cohort, LLC Domain Security
  slug: simplecohortllc-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: simplecohortllc-com
tags:
- Software
- Consulting
- Artificial Intelligence
- Custom Development
- Michigan
website: https://www.simplecohortllc.com/
---
