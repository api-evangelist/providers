---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/noonswoon/security/noonswoon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noonswoon-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/noonswoon
- group: company
  title: ''
  type: Website
  url: https://noonswoonapp.com
created: '2026-07-17'
description: Noonswoon is an early-stage consumer mobile startup surfaced as a portfolio company of 500 Global and added to the API Evangelist network for enrichment. Its public GitHub organization (github.com/noonswoon) hosts a set of older mobile and social application projects (iOS/Android growth apps, a social-TV effort, and a web forum) dating from roughly 2012-2015. As of this enrichment pass the company publishes no developer portal, API documentation, OpenAPI, or SDKs, and its primary web property (noonswoonapp.com) returns a 502 backend error, indicating the consumer product is no longer actively operating. No public API surface was found to catalog; this profile captures the identity, domain-security posture, and source-code footprint that remain discoverable.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/noonswoon.png
layout: provider
modified: '2026-07-20'
name: Noonswoon
nav: Providers
network: true
overview: Noonswoon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile, Consumer, and Social.
random_paper: 8
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.45
  coverage:
    artifact_dirs: 5
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 4.8
  previous_composite: 2.5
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
screenshot: https://apis.io/screenshots/noonswoon/noonswoon-2026-08-07T185502.png
security:
- kind: domain-security
  name: Noonswoon Domain Security
  slug: noonswoon-domain-security
  summary_line: TLSv1.2 · HSTS
slug: noonswoon
tags:
- Company
- Mobile
- Consumer
- Social
website: https://noonswoonapp.com
---
