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
- description: GraphQL API for Bojangles store data
  name: Bojangles Store GraphQL API
  slug: bojangles-store-graphql-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bojangles/hosts/bojangles-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bojangles-hosts.yml
- group: other
  href: https://artifacts.apis.io/bojangles/vendors/bojangles-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bojangles-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bojangles.com/terms-of-use
- group: start
  title: ''
  type: SignUp
  url: https://www.bojangles.com/account/signup/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bojangles.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/bojangles/security/bojangles-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bojangles-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bojangles.com
created: '2026-12-12'
description: 'Bojangles is a company surfaced via the API Evangelist harvest backlog (source: secondary-market-caplight) and added to the network as a stub for full-pipeline profiling.'
image: https://doordash-static.s3.amazonaws.com/media/restaurant/cover/0498a1d0-18b2-4a02-a7a0-3c08bb33578f.jpg
layout: provider
modified: '2026-12-12'
name: Bojangles
nav: Providers
network: true
overview: 'Bojangles is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Bojangles'' developer surface includes signup flow and 6 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.54
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.5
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bojangles Domain Security
  slug: bojangles-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bojangles
tags:
- Company
website: https://bojangles.com
---
