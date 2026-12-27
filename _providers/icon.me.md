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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Icon provides a creative advertising platform; API documentation is not publicly machine‑readable.
  name: Icon API
  slug: icon-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: agent
  href: https://artifacts.apis.io/icon.me/llms/icon.me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/icon.me-llms.txt
- group: other
  href: https://artifacts.apis.io/icon.me/hosts/icon.me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/icon.me-hosts.yml
- group: other
  href: https://artifacts.apis.io/icon.me/vendors/icon.me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/icon.me-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.icon.com/articles/6309672635-getting-started-with-creative-library
- group: auth
  href: https://artifacts.apis.io/icon.me/security/icon.me-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/icon.me-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/icon.me/security/icon.me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/icon.me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://icon.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.icon.com/
- group: operate
  title: ''
  type: Support
  url: https://help.icon.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.icon.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://icon.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://icon.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://icon.com/pricing
coverage:
  checked: '2026-12-03'
  detail: Documentation pages list features but provide no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://help.icon.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Icon is a creative advertising platform that connects brands with a network of creators to produce short-form video ads. The service offers a suite of tools including Creative Library, Asset Generator, Photoshoot, Adspy, Creative Analytics, and AdGPT, enabling users to generate, manage, and analyze ad content. Icon provides a marketplace for creators, revenue sharing, and end‑to‑end production support, targeting businesses seeking authentic, human‑generated advertising without relying on AI‑only solutions.
image: https://icon.com/opengraph-image?v=2026-08-24-format-montage-full-bleed
layout: provider
modified: '2026-12-03'
name: Icon.me
nav: Providers
network: true
overview: 'Icon.me is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Creative Platform, Video Ads, Marketplace, and Creator Network.


  Icon.me''s developer surface includes getting-started guide, documentation, support, pricing, and 10 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 16.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.79
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/icon.me/icon.me-2026-12-08T215814.png
security:
- kind: domain-security
  name: Icon.me Domain Security
  slug: icon.me-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Icon.me Vulnerability Disclosure
  slug: icon.me-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: icon.me
tags:
- Advertising
- Creative Platform
- Video Ads
- Marketplace
- Creator Network
- Company
website: https://icon.com/
---
