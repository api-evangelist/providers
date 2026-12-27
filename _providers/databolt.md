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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/databolt/security/databolt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/databolt-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/databolt/llms/databolt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/databolt-llms.txt
- group: company
  title: ''
  type: Website
  url: https://databolt.io
- group: other
  title: ''
  type: Services
  url: https://databolt.io/#services
- group: other
  title: ''
  type: Products
  url: https://databolt.io/#products
- group: operate
  title: ''
  type: Contact
  url: https://databolt.io/#get-in-touch
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://databolt.io/privacy-policy.html
- group: other
  title: ''
  type: CookiePolicy
  url: https://databolt.io/cookies.html
- group: other
  href: https://artifacts.apis.io/databolt/privacy/databolt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/databolt-privacy-policy.yml
coverage:
  checked: '2026-08-13'
  detail: Databolt is a services agency whose entire web presence is one static Apache-served page at databolt.io with anchor-only navigation — /openapi.json, /api-docs, /llms.txt, /robots.txt, /sitemap.xml and every /.well-known/ path return 404, and api., developer. and docs.databolt.io do not resolve in DNS, so there is no API, portal, or SDK to profile.
  evidence:
  - status: 200
    url: https://databolt.io/
  - status: 404
    url: https://databolt.io/openapi.json
  - status: 404
    url: https://databolt.io/.well-known/agent-card.json
  - status: 0
    url: https://api.databolt.io/
  reason: no-developer-program
  state: none
created: '2024-01-01'
description: Databolt is a digital design agency that builds software applications, websites, and custom web platforms for startups and businesses. The agency offers UI/UX design, web development, WordPress and Prestashop premium themes, SEO services, and operates GPU- and CPU-optimized clusters for rendering and computational data processing.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/databolt.png
layout: provider
modified: '2026-08-13'
name: Databolt
nav: Providers
network: true
overview: Databolt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Agency, Custom Applications, Data Processing, Digital Design, and SEO.
random_paper: 3
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.84
  coverage:
    artifact_dirs: 6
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/databolt/databolt-2026-06-20T175629.png
security:
- kind: domain-security
  name: Databolt Domain Security
  slug: databolt-domain-security
  summary_line: TLSv1.3
slug: databolt
tags:
- Agency
- Custom Applications
- Data Processing
- Digital Design
- SEO
- UI/UX
- Web Development
- WordPress
website: https://databolt.io
---
