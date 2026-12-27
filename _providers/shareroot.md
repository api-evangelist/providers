---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/shareroot/security/shareroot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shareroot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shareroot.co
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ShareRoot
- group: build
  href: https://artifacts.apis.io/shareroot/packages/shareroot-packages.yml
  title: ''
  type: Packages
  url: packages/shareroot-packages.yml
- group: agent
  href: https://artifacts.apis.io/shareroot/llms/shareroot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shareroot-llms.txt
- group: commercial
  href: https://artifacts.apis.io/shareroot/plans/shareroot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shareroot-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shareroot/rate-limits/shareroot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shareroot-rate-limits.yml
coverage:
  checked: '2026-08-12'
  detail: 'ShareRoot Ltd was renamed Opyl Limited (ASX: OPL) after its December 2019 AGM and the brand was wound down — ludomade.com 301-redirects to opyl.ai, thesocialscience.com.au no longer resolves, no api/developer/docs/app subdomain of shareroot.co exists in DNS, the ShareRoot GitHub organization has had no push since 2017, and shareroot.co itself is a stale legacy site whose last readable archived pages (2024) show a UGC marketing brochure with injected SEO-spam and no developer program anywhere on it.'
  evidence:
  - status: 202
    url: https://shareroot.co/openapi.json
  - status: 301
    url: https://ludomade.com/
  - status: 200
    url: https://web.archive.org/web/20240713162126/https://www.shareroot.co/products/
  - status: 200
    url: https://api.github.com/orgs/ShareRoot/repos
  reason: defunct
  state: none
created: '2026-07-17'
description: 'ShareRoot was a user-generated content (UGC) marketing platform and, as ShareRoot Ltd (ASX: SRO), an Australian listed group headquartered in St Kilda, Victoria. Its brands were the ShareRoot platform for legally acquiring, organising and displaying UGC and brand-ambassador content (social walls, Facebook tabs, contests, experiential galleries and UGC on product pages), The Social Science, a marketing agency for Australia''s life sciences and health technology sectors, and Ludomade, a digital-experience studio doing web design, mobile games, VR/AR and experiential activations. Shareholders approved a rename to Opyl Limited (ASX: OPL) at the December 2019 annual general meeting, and the group repositioned into artificial intelligence for clinical trials and digital health; ludomade.com now redirects to opyl.ai. ShareRoot never published a developer program, API documentation, machine-readable specification or client SDK, and shareroot.co is now a stale legacy site sitting behind
  a bot challenge. This profile captures the company identity, a live domain-security probe, a recorded-absence well-known probe, and the two first-party open-source npm utilities the ShareRoot engineering team published in 2016.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shareroot.png
layout: provider
modified: '2026-08-12'
name: ShareRoot
nav: Providers
network: true
overview: ShareRoot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Social Media, User Generated Content, and Digital Experience.
plans:
- name: ShareRoot Plans Pricing
  plan_count: 0
  slug: shareroot-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: ShareRoot Rate Limits
  slug: shareroot-rate-limits
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.18
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shareroot/shareroot-2026-10-11T192453.png
security:
- kind: domain-security
  name: ShareRoot Domain Security
  slug: shareroot-domain-security
  summary_line: TLSv1.3
slug: shareroot
tags:
- Company
- Marketing
- Social Media
- User Generated Content
- Digital Experience
- Advertising
website: https://shareroot.co
---
