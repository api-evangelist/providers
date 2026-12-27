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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/scoutzie/plans/scoutzie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scoutzie-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/scoutzie/security/scoutzie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scoutzie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scoutzie.com
- group: company
  title: ''
  type: About
  url: https://scoutzie.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://scoutzie.com/agency#pricing
- group: start
  title: ''
  type: SignUp
  url: https://hello.scoutzie.com/login
- group: start
  title: ''
  type: Login
  url: https://hello.scoutzie.com/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scoutzie/
created: '2026-07-17'
description: Scoutzie is a Y Combinator-founded company (2012) led by Kirill Zubovsky. It launched as a curated marketplace connecting startups with top mobile designers and developers, operating from 2012 to 2020, and has since transformed into an AI-powered MVP (minimum viable product) development agency that builds and ships startup products in roughly two weeks. Today Scoutzie sells product-development services, an MVP Agent, founder training, and SEO consulting rather than a public developer API. It was surfaced through the a16z portfolio graph and enriched here as an API Evangelist network company profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scoutzie.png
layout: provider
modified: '2026-07-21'
name: Scoutzie
nav: Providers
network: true
overview: 'Scoutzie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agency, MVP, Startups, and Product Development.


  Scoutzie''s developer surface includes pricing, signup flow, and 6 more developer resources.'
plans:
- name: Scoutzie Plans Pricing
  plan_count: 3
  slug: scoutzie-plans-pricing
random_paper: 6
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 11.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.82
  coverage:
    artifact_dirs: 5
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scoutzie/scoutzie-2026-09-02T154601.png
security:
- kind: domain-security
  name: Scoutzie Domain Security
  slug: scoutzie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scoutzie
tags:
- Company
- Agency
- MVP
- Startups
- Product Development
- Software Development
- Design
- Artificial Intelligence
website: https://scoutzie.com
---
