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
  href: https://artifacts.apis.io/shepherd/security/shepherd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shepherd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shepherdinsurance.com
- group: company
  title: ''
  type: Blog
  url: https://shepherdinsurance.com/blog
- group: company
  title: ''
  type: About
  url: https://shepherdinsurance.com/about
- group: operate
  title: ''
  type: Support
  url: https://shepherdinsurance.com/contact
- group: company
  title: ''
  type: Website
  url: https://www.shepherdinsurance.com/
- group: company
  title: ''
  type: Blog
  url: https://www.shepherdinsurance.com/blog
created: '2026-07-17'
description: Shepherd is a technology-driven commercial insurance provider offering coverage for the builders and operators shaping the physical world. It underwrites Primary Casualty, Excess Casualty, and Builder's Risk lines for the construction and renewable-energy sectors, using data and an in-house AI underwriting engine (Nova) to deliver faster indications and modernized risk assessment. Shepherd sells through insurance brokers rather than exposing a public developer platform; it has issued 1,500+ policies across $400B+ in insured volume. This API Evangelist profile was surfaced as a portfolio company of Costanoa Ventures and enriched by the pipeline; no public API, developer portal, or machine-readable specification was found.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shepherd.png
layout: provider
modified: '2026-07-21'
name: Shepherd
nav: Providers
network: true
overview: 'Shepherd is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurtech, Insurance, Construction, and Commercial Insurance.


  Shepherd''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.18
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shepherd/shepherd-2026-09-02T155132.png
security:
- kind: domain-security
  name: Shepherd Domain Security
  slug: shepherd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shepherd
tags:
- Company
- Insurtech
- Insurance
- Construction
- Commercial Insurance
- Underwriting
- Renewable Energy
- Technology
website: https://shepherdinsurance.com
---
