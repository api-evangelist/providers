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
  href: https://artifacts.apis.io/crowdery/security/crowdery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crowdery-domain-security.yml
- group: company
  title: Crowdery Website (parked placeholder)
  type: Website
  url: https://crowdery.com/
- group: other
  title: a16z Investment List
  type: InvestmentList
  url: https://a16z.com/investment-list/
- group: other
  title: Crowdery homepage (Internet Archive, 2013)
  type: Archive
  url: http://web.archive.org/web/20131220212321/http://www.crowdery.com/
- group: auth
  href: https://artifacts.apis.io/crowdery/security/crowdery-domain-security.yml
  title: Domain Security Probe
  type: DomainSecurity
  url: security/crowdery-domain-security.yml
created: '2026-07-17'
description: 'Crowdery was a consumer retail and e-commerce startup backed by a16z, listed on the a16z investment list. Its product inverted the traditional retail sales model: shoppers voted on product designs from a curated set, Crowdery assembled a personalized marketplace from each shopper''s top picks, and the highest-voted products were opened for pre-order at a discount. For brands it offered consumer feedback loops, pre-production demographic analytics, and pre-orders intended to de-risk manufacturing runs. The company never shipped a public API or developer program. As of July 2026 Crowdery appears defunct: the apex domain crowdery.com serves a Doteasy hosting placeholder page, www.crowdery.com still delegates to a decommissioned Heroku prelaunch application that returns 404, and no developer portal, documentation, GitHub organization, or API surface could be found. This profile is retained as a historical a16z portfolio record with no API surface to enrich.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crowdery.png
layout: provider
modified: '2026-07-20'
name: Crowdery
nav: Providers
network: true
overview: Crowdery is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Consumer, and Marketplace.
random_paper: 39
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 3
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
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Crowdery Domain Security
  slug: crowdery-domain-security
  summary_line: no transport/DNS hardening detected
slug: crowdery
tags:
- Company
- Retail
- E-Commerce
- Consumer
- Marketplace
- Crowdsourcing
- Pre-Order
- Defunct
- No API
website: https://crowdery.com/
---
