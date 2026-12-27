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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/lawdingo/security/lawdingo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lawdingo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lawdingo.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Lawdingo
created: '2026-07-17'
description: Lawdingo is a New York City legal-technology company founded in 2012 by Nikhil Nirmel and Dan Langevin, and a Y Combinator Winter 2013 alum backed by Andreessen Horowitz, General Catalyst and AltaIR Capital. It launched as a consumer marketplace for talking to a lawyer on demand, then pivoted to serving law firms and corporate legal departments with remote paralegals and contract attorneys — legal research, litigation drafting, court filing and discovery support — delivered through an online platform where clients assign work, share documents, deposit funds and track hours. Lawdingo publishes no public API, developer portal or SDKs, and as of this enrichment pass its lawdingo.com and www.lawdingo.com domains both return HTTP 404 "Site Not Found" from an unpublished Framer site, leaving no live web surface to harvest.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lawdingo.png
layout: provider
modified: '2026-07-19'
name: Lawdingo
nav: Providers
network: true
overview: Lawdingo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Tech, Legal Services, and Paralegal.
random_paper: 13
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.34
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lawdingo/lawdingo-2026-10-11T190345.png
security:
- kind: domain-security
  name: Lawdingo Domain Security
  slug: lawdingo-domain-security
  summary_line: TLSv1.3
slug: lawdingo
tags:
- Company
- Legal
- Legal Tech
- Legal Services
- Paralegal
- Marketplace
- Professional Services
- Y Combinator
website: https://www.lawdingo.com/
---
