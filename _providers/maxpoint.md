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
coverage:
  checked: '2026-08-13'
  detail: MaxPoint Interactive was acquired by Valassis in August 2017 and the brand was retired inside Valassis Digital/Vericast; maxpoint.com and maxpointinteractive.com now resolve to a parked host at 209.59.188.22 that answers a bare Apache 403 Forbidden on every path including "/" and /robots.txt, and the github.com/maxpoint organization has 0 public repos and forwards to a handle since reclaimed by an unrelated company.
  evidence:
  - status: 403
    url: https://maxpoint.com/
  - status: 403
    url: https://maxpoint.com/.well-known/security.txt
  - status: 403
    url: https://maxpoint.com/openapi.json
  - status: 403
    url: https://maxpointinteractive.com/
  - status: 200
    url: https://api.github.com/orgs/maxpoint
  reason: defunct
  state: none
created: '2026-07-17'
description: 'MaxPoint (MaxPoint Interactive, Inc.) was a Morrisville, North Carolina marketing technology company that built a hyperlocal programmatic advertising platform, matching neighborhood-level ("Digital Zip") consumer intelligence to online media buys so brands and retailers could tie digital advertising to in-store sales. It was funded by Trinity Ventures among others, went public on the NYSE as MXPT in March 2015, and was acquired by Valassis Communications in August 2017 for roughly $95 million, where it was folded into Valassis Digital. Valassis was later unified under the Vericast brand, which divested its adtech business in 2024. MaxPoint no longer operates as an independent company or product line: maxpoint.com and maxpointinteractive.com are dead hosts returning HTTP 403 on every path with a mismatched TLS certificate, api./developer./docs.maxpoint.com do not resolve, the github.com/maxpoint organization is empty and forwards to a handle now owned by an unrelated company,
  and valassisdigital.com is NXDOMAIN. There is no public API, developer program, or machine-readable contract to profile.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/maxpoint.png
layout: provider
modified: '2026-09-15'
name: MaxPoint
nav: Providers
network: true
overview: MaxPoint is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Advertising, AdTech, and Programmatic Advertising.
random_paper: 0
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 1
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
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: maxpoint
tags:
- Company
- Marketing
- Advertising
- AdTech
- Programmatic Advertising
- Retail Media
- Acquired
- Defunct
---
