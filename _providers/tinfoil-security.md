---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - '{''url'': ''https://tinfoilsecurity.com'', ''status'': 302, ''note'': ''declared website redirects to https://www.blackduck.com:443/ — a different registrable domain (tinfoilsecurity.com -> blackduck.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 0
common:
- group: other
  title: ''
  type: ParentCompany
  url: https://apis.io/providers/synopsys/
- group: company
  title: ''
  type: Website
  url: https://tinfoilsecurity.com
created: '2026-07-17'
description: Tinfoil Security was a web application and API security scanning company that provided automated dynamic (DAST) vulnerability testing for web apps and REST APIs. It was acquired by Synopsys in 2016 and folded into the Synopsys Software Integrity Group, which later became Black Duck. As of this enrichment pass its domain tinfoilsecurity.com no longer serves an independent site — every path returns an HTTP 302 redirect to blackduck.com — and there is no standalone Tinfoil Security developer portal, API documentation, OpenAPI definition, package registry presence, or /.well-known discovery surface remaining. This profile was surfaced as a 500 Global portfolio company and is retained as an acquired/defunct lead with no live API surface to harvest.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tinfoil-security.png
layout: provider
modified: '2026-07-21'
name: Tinfoil Security
nav: Providers
network: true
overview: Tinfoil Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Application Security, Vulnerability Scanning, and DAST.
random_paper: 10
score:
  band: minimal
  composite: 2.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 4.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.03
  coverage:
    artifact_dirs: 3
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: never_enriched
  previous_composite: 2.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tinfoil-security/tinfoil-security-2026-09-02T163809.png
slug: tinfoil-security
tags:
- Company
- Security
- Application Security
- Vulnerability Scanning
- DAST
- API Security
- Acquired
website: https://tinfoilsecurity.com
---
