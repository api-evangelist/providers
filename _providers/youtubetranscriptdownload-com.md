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
- description: Free REST API providing transcript data in multiple formats. Endpoints are documented on the provider's site.
  name: YouTube Transcript API
  slug: youtube-transcript-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/youtubetranscriptdownload-com/plans/youtubetranscriptdownload-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/youtubetranscriptdownload-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/youtubetranscriptdownload-com/hosts/youtubetranscriptdownload-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/youtubetranscriptdownload-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/youtubetranscriptdownload-com/vendors/youtubetranscriptdownload-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/youtubetranscriptdownload-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://youtubetranscriptdownload.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://youtubetranscriptdownload.com/privacy
- group: start
  title: ''
  type: Login
  url: https://youtubetranscriptdownload.com/sign-in
- group: auth
  href: https://artifacts.apis.io/youtubetranscriptdownload-com/security/youtubetranscriptdownload-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/youtubetranscriptdownload-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://youtubetranscriptdownload.com/
- group: docs
  title: ''
  type: Documentation
  url: https://youtubetranscriptdownload.com/youtube-transcript-api
- group: commercial
  title: ''
  type: Pricing
  url: https://youtubetranscriptdownload.com/pricing
coverage:
  checked: '2026-11-29'
  detail: Provider documentation is HTML pages without any OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://youtubetranscriptdownload.com/youtube-transcript-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: YouTube Transcript Downloader provides a free online service that converts YouTube video subtitles into downloadable text formats such as TXT, SRT, VTT, and more. Users can extract transcripts from individual videos, channels, or playlists without needing to sign up. The platform also offers bulk extraction tools for larger collections, making it easy to obtain and reuse video captions for various purposes.
image: https://youtubetranscriptdownload.com/og.jpg
layout: provider
modified: '2026-11-28'
name: YouTube Transcript Downloader
nav: Providers
network: true
overview: 'YouTube Transcript Downloader is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, YouTube, Transcript, Downloader, and Free.


  YouTube Transcript Downloader''s developer surface includes documentation, pricing, and 8 more developer resources.'
plans:
- name: YouTube Transcript Downloader Plans Pricing
  plan_count: 3
  slug: youtubetranscriptdownload-com-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 20.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: YouTube Transcript Downloader Domain Security
  slug: youtubetranscriptdownload-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: youtubetranscriptdownload-com
tags:
- Company
- YouTube
- Transcript
- Downloader
- Free
website: https://youtubetranscriptdownload.com/
---
