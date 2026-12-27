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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Implements the Pusher protocol (channels, private channels, presence channels, encrypted channels) for drop-in compatibility with Pusher client SDKs. Server-side publish via REST, client-side subscrib
  name: Soketi Pusher-Compatible API
  slug: pusher-compatible-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://soketi.app/blog/
- group: company
  title: ''
  type: Website
  url: https://soketi.app/
- group: auth
  href: https://artifacts.apis.io/soketi/security/soketi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/soketi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/soketi/security/soketi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soketi-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/soketi
- group: start
  title: ''
  type: Portal
  url: https://soketi.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.soketi.app/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/soketi/soketi
- group: commercial
  title: ''
  type: License
  url: https://github.com/soketi/soketi/blob/master/LICENSE
- group: commercial
  href: https://artifacts.apis.io/soketi/plans/soketi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soketi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/soketi/rate-limits/soketi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/soketi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/soketi/finops/soketi-finops.yml
  title: ''
  type: FinOps
  url: finops/soketi-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.soketi.app/llms.txt
- group: commercial
  href: https://artifacts.apis.io/soketi/terms/soketi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/soketi-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/soketi/data-license/soketi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/soketi-data-license.yml
created: '2026-05-08'
description: Soketi is a next-gen, Pusher-compatible, open-source WebSocket server. It implements the Pusher protocol so existing Pusher SDKs and applications can drop-in replace Pusher Channels with self-hosted Soketi. Written in Node/TypeScript with Rust adapter; deployed via npm, Docker, Kubernetes, or systemd. Open source under MIT license.
finops:
- has_sources: true
  method: generated
  name: Soketi Finops
  primary_unit: ''
  service_category: Realtime Infrastructure
  slug: soketi-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/soketi.png
layout: provider
modified: '2026-10-06'
name: Soketi
nav: Providers
network: true
overview: 'Soketi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real-Time, WebSocket, Open Source, Pusher Protocol, and Self-Host.


  Soketi''s developer surface includes engineering blog, developer portal, documentation, GitHub presence, and 11 more developer resources.'
plans:
- name: Soketi Plans Pricing
  plan_count: 1
  slug: soketi-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: Soketi Rate Limits
  slug: soketi-rate-limits
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 16.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.3
  coverage:
    artifact_dirs: 11
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 16.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/soketi/soketi-2026-06-20T194139.png
security:
- kind: domain-security
  name: Soketi Domain Security
  slug: soketi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Soketi Vulnerability Disclosure
  slug: soketi-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: soketi
tags:
- Real-Time
- WebSocket
- Open Source
- Pusher Protocol
- Self-Host
- Drop-in
website: https://soketi.app/
---
