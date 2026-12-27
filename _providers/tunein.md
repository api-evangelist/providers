---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The TuneIn Platform API is a partner-facing REST API (OAuth 2.0) for embedding TuneIn''s full audio service into third-party devices and ecosystems. It exposes endpoints for categories, user profiles, '
  name: TuneIn Platform API
  slug: tunein-platform-api
- baseURL: https://opml.radiotime.com
  baseurl_source: declared
  description: The Browse.ashx API from TuneIn — 1 operation(s) for browse.ashx.
  name: TuneIn Browse.ashx API
  slug: tunein-browse-ashx-api
- baseURL: https://opml.radiotime.com
  baseurl_source: declared
  description: The Describe.ashx API from TuneIn — 1 operation(s) for describe.ashx.
  name: TuneIn Describe.ashx API
  slug: tunein-describe-ashx-api
- baseURL: http://air.radiotime.com
  baseurl_source: contract
  description: The Playing.ashx API from TuneIn — 1 operation(s) for playing.ashx.
  name: TuneIn Playing.ashx API
  slug: tunein-playing-ashx-api
- baseURL: https://opml.radiotime.com
  baseurl_source: declared
  description: The Search.ashx API from TuneIn — 1 operation(s) for search.ashx.
  name: TuneIn Search.ashx API
  slug: tunein-search-ashx-api
- baseURL: https://opml.radiotime.com
  baseurl_source: declared
  description: The Tune.ashx API from TuneIn — 1 operation(s) for tune.ashx.
  name: TuneIn Tune.ashx API
  slug: tunein-tune-ashx-api
artifact_total: 17
collections:
- collection_type: open
  name: TuneIn Streaming API (OPML/RadioTime) Browse.ashx API
  slug: open-tunein-browse-ashx-api
- collection_type: open
  name: TuneIn Streaming API (OPML/RadioTime) Describe.ashx API
  slug: open-tunein-describe-ashx-api
- collection_type: open
  name: TuneIn Streaming API (OPML/RadioTime) Playing.ashx API
  slug: open-tunein-playing-ashx-api
- collection_type: open
  name: TuneIn Streaming API (OPML/RadioTime) Search.ashx API
  slug: open-tunein-search-ashx-api
- collection_type: open
  name: TuneIn Streaming API (OPML/RadioTime) Tune.ashx API
  slug: open-tunein-tune-ashx-api
common:
- group: company
  title: ''
  type: Blog
  url: https://tunein.com/press/
- group: auth
  href: https://artifacts.apis.io/tunein/security/tunein-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tunein-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tunein.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.tunein.com/cfp_login
- group: other
  title: ''
  type: Broadcaster API
  url: https://tunein.com/broadcasters/api/
- group: operate
  title: ''
  type: Status
  url: https://status.tunein.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tunein
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/tunein/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/tunein/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/tunein/refs/heads/main/finops/finops.yml
created: '2026-06-13'
description: TuneIn is an internet radio and podcast platform providing REST and OPML-based APIs for accessing live radio stations, sports audio, news, podcasts, and searching audio content worldwide. The platform offers two primary API surfaces — the public OPML/RadioTime streaming API for browsing and tuning stations, and the AIR (Broadcaster) API for submitting real-time now-playing metadata.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tunein.png
jsonld:
- class_count: 0
  name: Tunein Context
  property_count: 0
  slug: tunein
layout: provider
modified: '2026-10-06'
name: TuneIn
nav: Providers
network: true
overview: 'TuneIn publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Browse.ashx API, Describe.ashx API, Playing.ashx API, and 3 more. Tagged areas include Radio, Internet Radio, Podcasts, Streaming Audio, and Sports Audio.


  The TuneIn catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TuneIn''s developer surface includes engineering blog, status page, and 8 more developer resources.'
plans:
- name: Plans
  plan_count: 4
  slug: plans
random_paper: 19
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: TuneIn API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 1
  slug: tunein-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 27.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.81
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.5
    catalog_earned_first_party: 0.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 54.2
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.8
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/tunein/tunein-2026-06-20T195830.png
security:
- kind: domain-security
  name: TuneIn Domain Security
  slug: tunein-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tunein
tags:
- Radio
- Internet Radio
- Podcasts
- Streaming Audio
- Sports Audio
- News Audio
- Music
website: https://tunein.com/
---
