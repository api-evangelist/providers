---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: other
  href: https://artifacts.apis.io/volvo-com/hosts/volvo-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/volvo-com-hosts.yml
- group: other
  title: Volvo Cars (acquirer, September 2017)
  type: Successor
  url: https://www.volvocars.com/
coverage:
  checked: '2026-12-24'
  detail: Luxe stopped valet operations in April 2017 and was acquired by Volvo Cars; luxevalet.com now serves only a frozen marketing page (with unrelated injected links) and no developer, API or docs link, and volvo.com is the Volvo brand portal that never mentions Luxe.
  evidence:
  - status: 200
    url: https://luxevalet.com/
  - status: 200
    url: https://www.volvo.com/en/
  reason: defunct
  state: none
created: '2026-12-24'
description: 'Luxe (5ecret 5tar Inc., founded as Luxe Valet in 2013 in San Francisco) operated an on-demand valet parking and car services mobile app: customers requested a valet to park, fuel, wash, charge, service or return their car. Luxe ceased valet operations in April 2017 and was acquired by Volvo Cars in September 2017. This record came from the Kindred Ventures portfolio, which links Luxe to volvo.com because of that acquisition; volvo.com is the Volvo brand portal and not a Luxe property. Luxe never published a public API or developer program, and the same company is also profiled at api-evangelist/luxe.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/luxe.png
layout: provider
modified: '2026-12-24'
name: Luxe
nav: Providers
network: true
overview: Luxe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Parking, Mobility, and Consumer.
random_paper: 10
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
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
    - owner: catalog
      reason: never_enriched
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: volvo-com
tags:
- Company
- Automotive
- Parking
- Mobility
- Consumer
- Defunct
---
