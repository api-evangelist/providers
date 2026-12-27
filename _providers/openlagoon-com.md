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
- description: OpenLagoon provides a REST API for scheduling, video rooms, and recordings, authenticated via API keys.
  name: OpenLagoon Scheduling & Video API
  slug: openlagoon-scheduling-video-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/openlagoon-com/plans/openlagoon-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openlagoon-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/openlagoon-com/llms/openlagoon-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openlagoon-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/openlagoon-com/well-known/openlagoon-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openlagoon-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/openlagoon-com/hosts/openlagoon-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openlagoon-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/openlagoon-com/vendors/openlagoon-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openlagoon-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openlagoon.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openlagoon.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://openlagoon.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://openlagoon.com/blog/
- group: auth
  href: https://artifacts.apis.io/openlagoon-com/security/openlagoon-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openlagoon-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openlagoon.com
- group: docs
  title: ''
  type: Documentation
  url: https://openlagoon.com/developers/
coverage:
  checked: '2026-12-07'
  detail: Provider docs are HTML only and no OpenAPI/AsyncAPI/GraphQL spec was found at the API host.
  evidence:
  - status: 404
    url: https://api.openlagoon.com/openapi.json
  - status: 200
    url: https://openlagoon.com/developers/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-07'
description: 'OpenLagoon is a company surfaced via the API Evangelist harvest backlog (source: new-submission) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-07'
name: OpenLagoon
nav: Providers
network: true
overview: 'OpenLagoon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Scheduling, Payments, Booking, and Branding.


  OpenLagoon''s developer surface includes pricing, engineering blog, documentation, and 9 more developer resources.'
plans:
- name: OpenLagoon Plans Pricing
  plan_count: 3
  slug: openlagoon-com-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 19.5
      score: 13.9
      weight: 0.15
    base: 16.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.99
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 12.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenLagoon Domain Security
  slug: openlagoon-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: openlagoon-com
tags:
- Scheduling
- Payments
- Booking
- Branding
website: https://openlagoon.com
---
