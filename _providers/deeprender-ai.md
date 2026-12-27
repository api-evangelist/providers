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
- group: other
  href: https://artifacts.apis.io/deeprender-ai/hosts/deeprender-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deeprender-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/deeprender-ai/vendors/deeprender-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deeprender-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.interdigital.com/info_page/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.interdigital.com/info_page/media
- group: other
  title: ''
  type: Leadership
  url: https://www.interdigital.com/company/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.interdigital.com/blog
- group: auth
  href: https://artifacts.apis.io/deeprender-ai/security/deeprender-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deeprender-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deeprender.ai
coverage:
  checked: '2026-12-15'
  detail: Deep Render was absorbed by InterDigital in October 2025 and deeprender.ai now 301s every path (including /openapi.json) to www.interdigital.com/video-lab; the archived site (May 2024) linked only blog, careers, team, contact and demo pages, with no API, SDK or developer docs, and api.deeprender.ai does not resolve.
  evidence:
  - status: 301
    url: https://deeprender.ai
  - status: 301
    url: https://deeprender.ai/openapi.json
  - status: 200
    url: https://www.interdigital.com/video-lab
  reason: defunct
  state: none
created: '2026-12-15'
description: Deep Render is a London-based startup, founded in 2018, that developed AI-based (neural) video and image compression technology. In October 2025 it was acquired by InterDigital, which folded Deep Render's AI video coding patent portfolio into its video portfolio and moved its team into the InterDigital Video Lab; the deeprender.ai domain now redirects to InterDigital's Video Lab page. No public API from Deep Render was found. Backed by Speedinvest.
image: https://www.interdigital.com/images/InterDigital-Logo-Registered.png
layout: provider
modified: '2026-12-15'
name: Deep Render
nav: Providers
network: true
overview: 'Deep Render is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video Compression, Image Compression, and Codecs.


  Deep Render''s developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: Deep Render Plans Pricing
  plan_count: 0
  slug: deeprender-ai-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Deep Render Rate Limits
  slug: deeprender-ai-rate-limits
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 15.1
      score: 7.3
      weight: 0.15
    base: 7.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.17
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.6
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Deep Render Domain Security
  slug: deeprender-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: deeprender-ai
tags:
- Company
- Artificial Intelligence
- Video Compression
- Image Compression
- Codecs
- Acquired
website: https://deeprender.ai
---
