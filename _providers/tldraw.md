---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The tldraw SDK is a React component library for embedding an infinite canvas with drawing tools, shapes, text, arrows, selection, accessibility, and theming. Used in production by Google, Shopify, Cli
  name: tldraw React SDK
  slug: tldraw-sdk
- description: tldraw provides a multiplayer sync layer (WebSocket-based) that customers can self-host or use through tldraw's offerings. Live cursors, real-time updates, persistence.
  name: tldraw Sync (Multiplayer)
  slug: tldraw-sync
artifact_total: 6
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/tldraw/tldraw/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/tldraw/tldraw/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/tldraw/tldraw/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/tldraw/tldraw/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/tldraw/tldraw/blob/main/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/tldraw/security/tldraw-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tldraw-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tldraw
- group: company
  title: ''
  type: Website
  url: https://www.tldraw.com/
- group: start
  title: ''
  type: Portal
  url: https://tldraw.dev/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/tldraw/tldraw
- group: commercial
  title: tldraw SDK License
  type: License
  url: https://github.com/tldraw/tldraw/blob/main/LICENSE.md
- group: commercial
  href: https://artifacts.apis.io/tldraw/plans/tldraw-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tldraw-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tldraw/rate-limits/tldraw-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tldraw-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tldraw/finops/tldraw-finops.yml
  title: ''
  type: FinOps
  url: finops/tldraw-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://tldraw.dev/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://tldraw.substack.com/feed
- group: commercial
  href: https://artifacts.apis.io/tldraw/terms/tldraw-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tldraw-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/tldraw/data-license/tldraw-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tldraw-data-license.yml
created: '2026-05-08'
description: tldraw is an infinite-canvas SDK for building whiteboard and canvas applications. The primary distribution is the `tldraw` React component package; tldraw also offers a multiplayer sync server. License is the tldraw SDK License (free with watermark for small businesses; paid commercial license to remove watermark).
finops:
- has_sources: true
  method: generated
  name: tldraw Finops
  primary_unit: ''
  service_category: Collaboration
  slug: tldraw-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tldraw.png
layout: provider
modified: '2026-05-08'
name: tldraw
nav: Providers
network: true
overview: 'tldraw is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Whiteboard, SDK, Canvas, React, and Multiplayer.


  tldraw''s developer surface includes developer portal, engineering blog, and 16 more developer resources.'
plans:
- name: tldraw Plans Pricing
  plan_count: 1
  slug: tldraw-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: tldraw Rate Limits
  slug: tldraw-rate-limits
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 17.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.18
  coverage:
    artifact_dirs: 11
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 17.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tldraw/tldraw-2026-06-20T195423.png
security:
- kind: domain-security
  name: tldraw Domain Security
  slug: tldraw-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tldraw
tags:
- Whiteboard
- SDK
- Canvas
- React
- Multiplayer
website: https://www.tldraw.com/
---
