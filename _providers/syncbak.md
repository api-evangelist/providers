---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/syncbak/security/syncbak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syncbak-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zeammedia.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zeam.com/about/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zeam.com/about/privacypolicy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zeammedia/
- group: agent
  href: https://artifacts.apis.io/syncbak/llms/syncbak-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/syncbak-llms.txt
- group: commercial
  href: https://artifacts.apis.io/syncbak/plans/syncbak-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/syncbak-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/syncbak/rate-limits/syncbak-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/syncbak-rate-limits.yml
coverage:
  checked: '2026-08-29'
  detail: Syncbak rebranded to Zeam Media in May 2024 and every syncbak.com path now 301s to zeammedia.com, whose entire navigation is About, Careers, News & Press and a Contact modal — there is no developer section, no API reference, no GitHub organization, and api./developer./ docs. subdomains on syncbak.com, zeammedia.com and zeam.com do not resolve in DNS at all.
  evidence:
  - status: 301
    url: https://www.syncbak.com/
  - status: 200
    url: https://zeammedia.com/
  - status: 500
    url: https://zeammedia.com/openapi.json
  - status: 404
    url: https://zeam.com/openapi.json
  - status: 404
    url: https://zeam.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/syncbak
  reason: no-developer-program
  state: none
created: '2026-08-29'
description: Syncbak is a Marion, Iowa media-technology company founded in 2009 by Jack Perry that built the streaming infrastructure local U.S. television broadcasters use to put their over-the-air signals online. Its SimpleSync / MediaMogul platform handles live-stream transcoding, cloud-based rights resolution and geo-location authentication, cloud DVR, device filtering, content management, stream monitoring, clipping, and dynamic ad insertion through its AdSync product, delivering station feeds to OTT destinations including Paramount+, Hulu, fuboTV, Amazon, Roku, Apple TV and the NFL across 200+ U.S. markets. The company rebranded to Zeam Media in May 2024 to match its Zeam consumer hyperlocal streaming app, and syncbak.com now redirects to zeammedia.com. Syncbak publishes no public developer program, API reference, or machine-readable contract; its platform is delivered to broadcasters and station groups under commercial agreement.
image: https://cdn.sanity.io/images/r7pd5g2i/production/5ce955d9ba99cc7e0dc069ca791c04e139bfe595-1200x630.jpg
layout: provider
modified: '2026-08-29'
name: Syncbak
nav: Providers
network: true
overview: Syncbak is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Broadcasting, Streaming, Video, and Media.
plans:
- name: Syncbak Plans Pricing
  plan_count: 0
  slug: syncbak-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Syncbak Rate Limits
  slug: syncbak-rate-limits
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.23
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/syncbak/syncbak-2026-09-02T161452.png
security:
- kind: domain-security
  name: Syncbak Domain Security
  slug: syncbak-domain-security
  summary_line: TLSv1.3 · HSTS
slug: syncbak
tags:
- Company
- Broadcasting
- Streaming
- Video
- Media
- OTT
- Television
- Advertising
- Local News
website: https://zeammedia.com/
---
