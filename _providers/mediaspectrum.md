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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/mediaspectrum/plans/mediaspectrum-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mediaspectrum-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/mediaspectrum/security/mediaspectrum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mediaspectrum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mediaspectrum.net/
- group: agent
  href: https://artifacts.apis.io/mediaspectrum/llms/mediaspectrum-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mediaspectrum-llms.txt
- group: company
  title: ''
  type: About
  url: https://mediaspectrum.net/about-2/
- group: other
  title: ''
  type: CaseStudies
  url: https://mediaspectrum.net/case-studies/
- group: operate
  title: ''
  type: Contact
  url: https://mediaspectrum.net/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mediaspectrum.net/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mediaspectrum-inc-/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/mediaspectrumus
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/MediaspectrumUS/
- group: other
  href: https://artifacts.apis.io/mediaspectrum/privacy/mediaspectrum-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mediaspectrum-privacy-policy.yml
coverage:
  checked: '2026-08-12'
  detail: Mediaspectrum's entire public presence is a 12-page WordPress brochure site whose own Yoast sitemap lists no developer, API, or pricing page; /developers, /api, /docs, /openapi.json, /graphql, /mcp and all eight /.well-known/ paths return 404, the platform is sold as a privately-hosted per-client "Core Cloud" deployment behind a contact-sales form, and the only machine-readable surface on the domain is the marketing site's own WordPress core REST API at /wp-json/.
  evidence:
  - status: 200
    url: https://mediaspectrum.net/page-sitemap.xml
  - status: 404
    url: https://mediaspectrum.net/developers
  - status: 404
    url: https://mediaspectrum.net/openapi.json
  - status: 404
    url: https://mediaspectrum.net/.well-known/agent-card.json
  - status: 404
    url: https://mediaspectrum.net/llms.txt
  - status: 302
    url: https://app.mediaspectrum.net/
  - status: 404
    url: https://ipad.mediaspectrum.net/Mediaspectrum/index.html
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Mediaspectrum is a cloud-based SaaS provider of multichannel advertising, content management, and publishing software for media companies and publishers. Founded in 2001 and headquartered in Miami, its platform manages the full advertising lifecycle -- proposal generation, packaging, scheduling, rating, workflow, trafficking, optimization, and billing -- alongside an integrated CRM and the ContentWatch content management system spanning print, web, mobile, video, social, and broadcast channels. The company raised a $35.8M investment from Insight Venture Partners in 2013 and counts Gannett, Dow Jones, and Trinity Mirror among its clients. No public API, developer portal, or SDKs are published as of this enrichment pass.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mediaspectrum.png
layout: provider
modified: '2026-08-12'
name: Mediaspectrum
nav: Providers
network: true
overview: Mediaspectrum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Publishing, Content Management, and Media.
plans:
- name: Mediaspectrum Plans Pricing
  plan_count: 0
  slug: mediaspectrum-plans-pricing
random_paper: 35
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.72
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mediaspectrum/mediaspectrum-2026-08-07T172332.png
security:
- kind: domain-security
  name: Mediaspectrum Domain Security
  slug: mediaspectrum-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mediaspectrum
tags:
- Company
- Advertising
- Publishing
- Content Management
- Media
- Software-as-a-Service
- AdTech
website: https://mediaspectrum.net/
---
