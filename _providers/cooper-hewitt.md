---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://collection.cooperhewitt.org/api'', ''status'': 301, ''note'': ''declared website redirects to https://www.si.edu/collections/cooper-hewitt — a different registrable domain (cooperhewitt.org -> si.edu), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
api_count: 1
apis:
- description: Smithsonian Design Museum
  name: Cooper Hewitt
  slug: cooper-hewitt
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/cooper-hewitt/security/cooper-hewitt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cooper-hewitt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://collection.cooperhewitt.org/api
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Blog
  url: https://www.cooperhewitt.org/blog/feed/
created: '2026-05-28'
description: Smithsonian Design Museum
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cooper-hewitt.png
layout: provider
modified: '2026-05-28'
name: Cooper Hewitt
nav: Providers
network: true
overview: 'Cooper Hewitt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Public APIs, Design, and Museums.


  Cooper Hewitt''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.48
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
    developer_ergonomics: 11.6
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 4.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cooper-hewitt/cooper-hewitt-2026-06-20T175007.png
security:
- kind: domain-security
  name: Cooper Hewitt Domain Security
  slug: cooper-hewitt-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: cooper-hewitt
tags:
- Public APIs
- Design
- Museums
website: https://collection.cooperhewitt.org/api
---
