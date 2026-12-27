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
api_count: 1
apis:
- description: Provides pricing data for car repairs via a public website; no machine-readable API contract was found.
  name: PriceMyRepair API
  slug: pricemyrepair-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/pricemyrepair-co-uk/llms/pricemyrepair-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pricemyrepair-co-uk-llms.txt
- group: agent
  href: https://artifacts.apis.io/pricemyrepair-co-uk/well-known/pricemyrepair-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pricemyrepair-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/pricemyrepair-co-uk/hosts/pricemyrepair-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pricemyrepair-co-uk-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pricemyrepair.co.uk/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pricemyrepair.co.uk/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://pricemyrepair.co.uk/guides/
- group: auth
  href: https://artifacts.apis.io/pricemyrepair-co-uk/security/pricemyrepair-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pricemyrepair-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pricemyrepair.co.uk/
coverage:
  checked: '2026-11-21'
  detail: OpenAPI endpoint returned HTML page not a spec, and no other machine-readable contract was found despite probing common locations.
  evidence:
  - status: 200
    url: https://app.pricemyrepair.co.uk/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PriceMyRepair provides a platform that offers transparent pricing for car repairs before booking. The service aggregates repair estimates, connects users with vetted garages, and aims to simplify vehicle maintenance costs. It emphasizes upfront pricing, user reviews, and a streamlined booking process to help car owners make informed decisions about repairs and maintenance.
layout: provider
modified: '2026-11-21'
name: PriceMyRepair
nav: Providers
network: true
overview: 'PriceMyRepair is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Repair, Pricing, Platform, and Car.


  PriceMyRepair''s developer surface includes documentation and 7 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 11.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.18
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PriceMyRepair Domain Security
  slug: pricemyrepair-co-uk-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pricemyrepair-co-uk
tags:
- Automotive
- Repair
- Pricing
- Platform
- Car
website: https://pricemyrepair.co.uk/
---
