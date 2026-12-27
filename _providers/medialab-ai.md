---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The Genius API exposes the music knowledge community behind genius.com: annotations (crowd-sourced explanations attached to a fragment of a document), referents (the fragments annotations attach to), '
  name: Genius API
  slug: genius-api
- baseURL: https://api.imgur.com/3/
  baseurl_source: declared
  description: 'The Imgur API (version 3) exposes the Imgur image-sharing and community platform over a RESTful HTTPS interface: image upload and retrieval, albums, the public gallery and its tags, comments, and acco'
  name: Imgur API
  slug: imgur-api
artifact_total: 15
collections:
- collection_type: postman
  name: Imgur API
  slug: postman-medialab-ai-imgur-api
common:
- group: commercial
  href: https://artifacts.apis.io/medialab-ai/plans/medialab-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/medialab-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/medialab-ai/mcp/medialab-ai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/medialab-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/medialab-ai/security/medialab-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medialab-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://medialab.la/
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/medialab-ai_stock/
- group: other
  title: ''
  type: Brands
  url: https://medialab.la/brands
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.imgur.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.genius.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.imgur.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.genius.com/#getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.imgur.com/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://rapidapi.com/imgur/api/imgur-9/pricing
- group: start
  title: ''
  type: SignUp
  url: https://api.imgur.com/oauth2/addclient
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/medialab-ai
- group: company
  title: ''
  type: Careers
  url: https://medialab.la/careers
- group: operate
  title: ''
  type: Contact
  url: https://medialab.la/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medialab.la/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medialab.la/privacy-policy
- group: build
  href: https://artifacts.apis.io/medialab-ai/packages/medialab-ai-packages.yml
  title: ''
  type: Packages
  url: packages/medialab-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/medialab-ai/packages/medialab-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/medialab-ai-packages.yml
- group: agent
  href: https://artifacts.apis.io/medialab-ai/well-known/medialab-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/medialab-ai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/medialab-ai/well-known/medialab-ai-genius-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/medialab-ai-genius-security.txt
- group: auth
  href: https://artifacts.apis.io/medialab-ai/security/medialab-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/medialab-ai-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://bugcrowd.com/engagements/Genius-VDP
- group: auth
  href: https://artifacts.apis.io/medialab-ai/authentication/medialab-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/medialab-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/medialab-ai/scopes/medialab-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/medialab-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/medialab-ai/conventions/medialab-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/medialab-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/medialab-ai/errors/medialab-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/medialab-ai-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/medialab-ai/rate-limits/medialab-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/medialab-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/medialab-ai/lifecycle/medialab-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/medialab-ai-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.imgur.com/
- group: operate
  href: https://artifacts.apis.io/medialab-ai/lifecycle/medialab-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/medialab-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/medialab-ai/conformance/medialab-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/medialab-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/medialab-ai/data-model/medialab-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/medialab-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/medialab-ai/components/medialab-ai-components.yml
  title: ''
  type: Components
  url: components/medialab-ai-components.yml
- group: build
  href: https://artifacts.apis.io/medialab-ai/examples/medialab-ai-imgur-examples.yml
  title: ''
  type: Examples
  url: examples/medialab-ai-imgur-examples.yml
- group: agent
  href: https://artifacts.apis.io/medialab-ai/llms/medialab-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medialab-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/medialab-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/medialab-ai/postman/medialab-ai-imgur-api.postman_collection.json
  title: ''
  type: Postman
  url: postman/medialab-ai-imgur-api.postman_collection.json
- group: commercial
  href: https://artifacts.apis.io/medialab-ai/terms/medialab-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/medialab-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/medialab-ai/privacy/medialab-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/medialab-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/medialab-ai/eligibility/medialab-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/medialab-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/medialab-ai/ai-preferences/medialab-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/medialab-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/medialab-ai/data-license/medialab-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/medialab-ai-data-license.yml
created: '2026-08-01'
description: MediaLab.AI Inc. is a Santa Monica, California holding company for consumer internet brands. Rather than building products from scratch, MediaLab acquires and operates established community and media properties, and monetizes them through advertising across an owned-and-operated portfolio that reaches roughly one in three US internet users each month. The portfolio includes Genius (music knowledge, lyrics and annotations), Imgur (image sharing and community), Kik (messaging), WorldStarHipHop (hip hop media), Whisper (anonymous sharing), Amino (interest communities) and DatPiff (mixtapes). MediaLab also operates Assembly Exchange, its owned-and-operated programmatic ad exchange. The company itself publishes no corporate developer portal; its public API surface is carried by two portfolio brands - the Genius API (docs.genius.com, OAuth 2.0, annotations/songs/artists/search) and the Imgur API v3 (apidocs.imgur.com, OAuth 2.0, images/albums/galleries/comments/accounts), the latter
  documented as a public Postman collection.
finops:
- has_sources: true
  method: derived
  name: MediaLab.AI Finops
  primary_unit: subscription
  service_category: ''
  slug: medialab-ai-finops
  template: false
image: https://cdn.prod.website-files.com/6434b7d63112666081bedeb0/643591619f8e24bf570e827e_medialab-webclip.jpg
layout: provider
modified: '2026-08-01'
name: MediaLab.AI
nav: Providers
network: true
overview: 'MediaLab.AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Imgur API, and 1 more. Tagged areas include Company, Media, Social, Advertising, and Content.


  MediaLab.AI''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, authentication, and 37 more developer resources.'
plans:
- name: MediaLab.AI Plans Pricing
  plan_count: 2
  slug: medialab-ai-plans-pricing
- name: MediaLab.AI Price Estimates
  plan_count: 0
  slug: medialab-ai-price-estimates
random_paper: 22
rate_limits:
- limit_count: 3
  name: MediaLab.AI Rate Limits
  slug: medialab-ai-rate-limits
scopes:
- name: MediaLab.AI Scopes
  scope_count: 4
  slug: medialab-ai-scopes
  summary_line: 4 scopes · authorizationCode/implicit
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    base: 44.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.79
  coverage:
    artifact_dirs: 30
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 4.5
    contract_quality: 7.8
    developer_ergonomics: 54.8
    discoverability: 73.2
    operational_transparency: 64.3
  previous_composite: 47.8
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/medialab-ai/medialab-ai-2026-08-07T172332.png
security:
- kind: authentication
  name: MediaLab.AI Authentication
  slug: medialab-ai-authentication
  summary_line: oauth2/http · 4 schemes
- kind: domain-security
  name: MediaLab.AI Domain Security
  slug: medialab-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MediaLab.AI Vulnerability Disclosure
  slug: medialab-ai-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
skill_count: 4
skills:
- name: Annotate a public web page with Genius
  slug: medialab-ai-genius-annotate-web-page
  url: https://artifacts.apis.io/medialab-ai/skills/medialab-ai-genius-annotate-web-page.md
- name: Look up a song and read its Genius annotations
  slug: medialab-ai-genius-lookup-song-annotations
  url: https://artifacts.apis.io/medialab-ai/skills/medialab-ai-genius-lookup-song-annotations.md
- name: Search and read the Imgur public gallery
  slug: medialab-ai-imgur-search-gallery
  url: https://artifacts.apis.io/medialab-ai/skills/medialab-ai-imgur-search-gallery.md
- name: Upload images to Imgur and collect them in an album
  slug: medialab-ai-imgur-upload-and-album
  url: https://artifacts.apis.io/medialab-ai/skills/medialab-ai-imgur-upload-and-album.md
slug: medialab-ai
tags:
- Company
- Media
- Social
- Advertising
- Content
- Image
- Music
- Messaging
- Community
- Holding Company
website: https://medialab.la/
---
