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
  href: https://artifacts.apis.io/synthace/security/synthace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synthace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.synthace.com/
- group: company
  title: ''
  type: Blog
  url: https://www.synthace.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.synthace.com/blog/rss.xml
- group: company
  title: ''
  type: About
  url: https://www.synthace.com/about
- group: operate
  title: ''
  type: ContactUs
  url: https://www.synthace.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.synthace.com/privacy-notice
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Synthace
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/synthace
- group: company
  title: ''
  type: Twitter
  url: https://x.com/synthace
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@synthace
- group: company
  title: ''
  type: Partners
  url: https://www.synthace.com/about/partners
- group: company
  title: ''
  type: News
  url: https://www.synthace.com/news-room
- group: build
  href: https://artifacts.apis.io/synthace/packages/synthace-packages.yml
  title: ''
  type: Packages
  url: packages/synthace-packages.yml
- group: commercial
  href: https://artifacts.apis.io/synthace/plans/synthace-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/synthace-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/synthace/rate-limits/synthace-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/synthace-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/synthace/llms/synthace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/synthace-llms.txt
- group: other
  href: https://artifacts.apis.io/synthace/privacy/synthace-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/synthace-privacy-policy.yml
coverage:
  checked: '2026-08-29'
  detail: Synthace ships no developer surface at all - its Antha platform at antha.com is a tenant-only single-page app whose entire /api/* namespace answers every unauthenticated request with a blanket JSON 401, and the docs.synthace.com hostname resolves to a Google Workspace Drive sign-in for @synthace.com staff rather than to a public reference.
  evidence:
  - status: 401
    url: https://antha.com/api/v1
  - status: 401
    url: https://antha.com/api/openapi.json
  - status: 302
    url: http://docs.synthace.com/
  - status: 404
    url: https://www.synthace.com/openapi.json
  - status: 404
    url: https://www.synthace.com/llms.txt
  - status: 404
    url: https://www.synthace.com/.well-known/agent-card.json
  reason: customer-only-docs
  state: gated
created: '2026-08-29'
description: Synthace is a London-headquartered life-science software company (offices in London, Boston and San Diego) behind Antha, a cloud digital-experiment platform for R&D teams. The platform lets biologists design multifactorial Design of Experiments (DOE) and Quality by Design (QbD) studies, simulate them ahead of time, compile them into machine-executable protocols that run on third-party lab automation hardware (Tecan, Formulatrix, SPT Labtech and others), and capture the resulting experimental data and metadata in a single structured, AI-ready record. Synthace is delivered as an authenticated tenant application at antha.com rather than as a developer product - as of 2026-08-29 the company publishes no developer portal, no API reference, no SDKs and no machine-readable contract on any public host, and the platform's own /api/* surface answers every unauthenticated request with a blanket JSON 401.
image: https://www.synthace.com/hubfs/nb-icons/synthace-logo.svg
layout: provider
modified: '2026-08-29'
name: Synthace
nav: Providers
network: true
overview: 'Synthace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Life Sciences, Biotechnology, Laboratory Automation, Design of Experiments, and Research and Development.


  Synthace''s developer surface includes engineering blog, YouTube channel, product news, and 15 more developer resources.'
plans:
- name: Synthace Plans Pricing
  plan_count: 0
  slug: synthace-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Synthace Rate Limits
  slug: synthace-rate-limits
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.68
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/synthace/synthace-2026-09-02T161629.png
security:
- kind: domain-security
  name: Synthace Domain Security
  slug: synthace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: synthace
tags:
- Life Sciences
- Biotechnology
- Laboratory Automation
- Design of Experiments
- Research and Development
- Scientific Data
- Cloud Platform
- Company
website: https://www.synthace.com/
---
