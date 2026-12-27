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
  checked: '2026-08-12'
  detail: StrikeAd was acquired by Sizmek in May 2015 and the brand was retired; strikead.com is now a GoDaddy-parked domain whose catch-all responder returns the identical 114-byte /lander HTML for every path - including a nonsense negative-control path - so its 200s on /.well-known/ and /openapi.json are parking shells, not documents.
  evidence:
  - status: 200
    url: https://strikead.com/this-path-does-not-exist-12345
  - status: 200
    url: https://strikead.com/.well-known/agent-card.json
  - status: 200
    url: https://strikead.com/openapi.json
  - status: 0
    url: https://api.strikead.com/
  - status: 200
    url: https://api.github.com/orgs/strikead
  reason: defunct
  state: none
created: '2026-07-17'
description: StrikeAd was a mobile advertising technology company, founded in New York City in 2010 and backed by Uncork Capital, that built Fusion - one of the first demand-side platforms (DSPs) built specifically for mobile programmatic advertising. Sizmek Inc. completed its acquisition of StrikeAd for approximately $11.7 million in May 2015 and folded the platform into Sizmek MDX; Sizmek itself was subsequently broken up, with its ad server going to Amazon and its DSP and DMP to Zeta Global. The StrikeAd brand no longer operates. Its primary domain (strikead.com) is now a parked domain on GoDaddy nameservers that answers every request - homepage, /.well-known/ discovery paths, and common contract paths alike - with the same 114-byte HTML lander redirect to /lander, confirmed against a negative-control path. The api., docs. and developer. subdomains do not resolve, and the github.com/strikead organization is named "ex-StrikeAd" and has zero public repositories. No developer portal, API
  documentation, OpenAPI definition, or other machine-readable API surface exists.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/strikead.png
layout: provider
modified: '2026-08-12'
name: StrikeAd
nav: Providers
network: true
overview: StrikeAd is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Mobile, AdTech, and Programmatic.
random_paper: 15
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.56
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
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 2.6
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
slug: strikead
tags:
- Company
- Advertising
- Mobile
- AdTech
- Programmatic
- DSP
---
