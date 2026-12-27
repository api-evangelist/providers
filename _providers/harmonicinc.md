---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
- description: REST API for the VOS360 media processing platform — manage assets, channels, services, live events, storage and packaging, DRM/encryption, graphics and jobs. Secured with OAuth 2.0 (Bearer access toke
  name: VOS 360 REST API
  slug: vos-360-rest-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.harmonicinc.com/insights/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.harmonicinc.com/insights/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.harmonicinc.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.harmonicinc.com/vos360/
- group: docs
  title: ''
  type: APIReference
  url: https://s3-us-west-1.amazonaws.com/vos360-public-api/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://techlibrary.harmonicinc.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/harmonicinc-com
- group: operate
  title: ''
  type: Support
  url: https://www.harmonicinc.com/technical-support/
- group: company
  title: ''
  type: Blog
  url: https://www.harmonicinc.com/broadband/insights/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.harmonicinc.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.harmonicinc.com/vos360/what-s-new-in-vos360
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.harmonicinc.com/terms-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.harmonicinc.com/privacy/
- group: auth
  href: https://artifacts.apis.io/harmonicinc/authentication/harmonicinc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/harmonicinc-authentication.yml
- group: design
  href: https://artifacts.apis.io/harmonicinc/lifecycle/harmonicinc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/harmonicinc-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/harmonicinc/security/harmonicinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harmonicinc-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/harmonicinc/llms/harmonicinc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/harmonicinc-llms.txt
- group: commercial
  href: https://artifacts.apis.io/harmonicinc/terms/harmonicinc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/harmonicinc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/harmonicinc/privacy/harmonicinc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/harmonicinc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/harmonicinc/eligibility/harmonicinc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/harmonicinc-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/harmonicinc/data-license/harmonicinc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/harmonicinc-data-license.yml
created: '2026-07-17'
description: 'Harmonic Inc. (NASDAQ: HLIT) is a video streaming and virtualized broadband technology company. Its VOS®360 Media SaaS orchestrates the entire live and on-demand video pipeline — ingest, transcoding, packaging, encryption, playout and delivery — while its cOS platform delivers virtualized DOCSIS 4.0 and fiber broadband access via Distributed Access Architecture (DAA) and Remote PHY. Harmonic serves 150+ operators worldwide including Comcast, Charter and Vodafone. The VOS 360 platform exposes a public REST API secured with OAuth 2.0 for managing assets, channels, services, live events, storage, DRM and jobs, enabling integration with third-party CMS and media workflows. This profile was surfaced as a portfolio company of Norwest Venture Partners and enriched from Harmonic''s public developer surface.'
image: https://www.harmonicinc.com/hubfs/Harmonic_Overview_VideoThumbnail.png
layout: provider
modified: '2026-10-06'
name: Harmonic
nav: Providers
network: true
overview: 'Harmonic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Video Streaming, Broadband, and Media.


  Harmonic''s developer surface includes engineering blog, documentation, API reference, support, changelog, authentication, and 15 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.24
      facet: regulatory
      mean: 20.4
      score: 12.1
      weight: 0.15
    base: 20.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.66
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 19.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/harmonicinc/harmonicinc-2026-07-25T220724.png
security:
- kind: authentication
  name: Harmonic Authentication
  slug: harmonicinc-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Harmonic Domain Security
  slug: harmonicinc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: harmonicinc
tags:
- Company
- Video
- Video Streaming
- Broadband
- Media
- Streaming
- Software-as-a-Service
- Telecommunications
website: https://www.harmonicinc.com
---
