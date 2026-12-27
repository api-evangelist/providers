---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OAuth2 (authorization code + PKCE) API for Bitmoji for Developers, providing access to a connected user's avatar ID, sticker packs, and sticker search. Served from bitmoji.api.snapchat.com/direct with
  name: Bitmoji Direct API
  slug: bitmoji-direct-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/bitstrips/security/bitstrips-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitstrips-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bitmoji.com
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Bitmoji/BitmojiForDevelopers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bitmoji
- group: auth
  href: https://artifacts.apis.io/bitstrips/authentication/bitstrips-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitstrips-authentication.yml
- group: design
  href: https://artifacts.apis.io/bitstrips/conformance/bitstrips-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitstrips-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bitstrips/llms/bitstrips-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitstrips-llms.txt
- group: agent
  href: https://artifacts.apis.io/bitstrips/well-known/bitstrips-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bitstrips-well-known.yml
created: '2026-07-17'
description: 'Bitstrips was a Toronto-based consumer software company, founded in 2007 by Jacob "Ba" Blackstock, that created the personalized comic platform Bitstrips and the personal-avatar app Bitmoji. Snap Inc. acquired Bitstrips in March 2016, retired the original Bitstrips comic product, and now operates the technology as Bitmoji. The public developer surface today is the Bitmoji Direct API (Bitmoji for Developers): an OAuth2 authorization-code-with-PKCE flow via www.bitmoji.com/connect that grants third-party apps access to a user''s avatar ID, sticker packs, and sticker search, served from bitmoji.api.snapchat.com/direct. Note that Snap has deprecated the "Bitmoji For Identity" product; the standalone stickers and search integrations remain documented. This profile was surfaced as a Kleiner Perkins portfolio company and enriched from the public Bitmoji developer documentation.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bitstrips.png
layout: provider
modified: '2026-07-18'
name: Bitstrips
nav: Providers
network: true
overview: 'Bitstrips is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Avatars, Stickers, and Bitmoji.


  Bitstrips'' developer surface includes documentation, authentication, and 6 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 12.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.26
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.3
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bitstrips/bitstrips-2026-07-25T203209.png
security:
- kind: authentication
  name: Bitstrips Authentication
  slug: bitstrips-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Bitstrips Domain Security
  slug: bitstrips-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bitstrips
tags:
- Company
- Consumer
- Avatars
- Stickers
- Bitmoji
- Messaging
- Image
- OAuth
- Social
- Authentication
website: https://www.bitmoji.com
---
