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
api_count: 1
apis:
- description: Searchable archive of community‑made audiobook cover art with endpoints for searching by book title, author, or visual style.
  name: AudiobookCovers API
  slug: audiobookcovers-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/audiobookcovers/hosts/audiobookcovers-hosts.yml
  title: ''
  type: Hosts
  url: hosts/audiobookcovers-hosts.yml
- group: other
  href: https://artifacts.apis.io/audiobookcovers/vendors/audiobookcovers-vendors.yml
  title: ''
  type: Vendors
  url: vendors/audiobookcovers-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.audiobookcovers.com/
- group: auth
  href: https://artifacts.apis.io/audiobookcovers/security/audiobookcovers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/audiobookcovers-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://audiobookcovers.com/
- group: docs
  title: ''
  type: Documentation
  url: https://audiobookcovers.com/about
- group: start
  title: ''
  type: GettingStarted
  url: https://audiobookcovers.com/search
- group: auth
  href: https://artifacts.apis.io/audiobookcovers/security/audiobookcovers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/audiobookcovers-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://audiobookcovers.com/
coverage:
  checked: '2026-10-28'
  detail: The developer portal at https://dev.audiobookcovers.com/ loads its content via JavaScript, preventing machine‑readable discovery of API specifications.
  evidence:
  - status: 200
    url: https://dev.audiobookcovers.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-28'
description: AudiobookCovers provides a searchable archive of community‑made audiobook cover art. Users can browse and download custom covers for any title, searching by book title, author, or visual style. The service is free, open to contributions, and aims to help listeners personalize their digital libraries with unique artwork.
image: https://audiobookcovers.com/favicon-32x32.png
layout: provider
modified: '2026-10-28'
name: AudiobookCovers
nav: Providers
network: true
overview: 'AudiobookCovers is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Audiobooks, Cover Art, Community, and Free.


  AudiobookCovers'' developer surface includes documentation, getting-started guide, and 7 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 11.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.65
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 9.6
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
screenshot: https://apis.io/screenshots/audiobookcovers/audiobookcovers-2026-11-03T121308.png
security:
- kind: domain-security
  name: AudiobookCovers Domain Security
  slug: audiobookcovers-domain-security
  summary_line: TLSv1.3 · DMARC
slug: audiobookcovers
tags:
- Company
- Audiobooks
- Cover Art
- Community
- Free
website: https://audiobookcovers.com/
---
