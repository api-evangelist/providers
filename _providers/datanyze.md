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
- group: company
  title: ''
  type: BlogRSS
  url: https://www.datanyze.com/feed
- group: auth
  href: https://artifacts.apis.io/datanyze/security/datanyze-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datanyze-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.datanyze.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Datanyze
- group: build
  href: https://artifacts.apis.io/datanyze/packages/datanyze-packages.yml
  title: ''
  type: Packages
  url: packages/datanyze-packages.yml
- group: commercial
  href: https://artifacts.apis.io/datanyze/plans/datanyze-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datanyze-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/datanyze/llms/datanyze-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datanyze-llms.txt
coverage:
  checked: '2026-08-13'
  detail: Datanyze ships only an end-user Chrome extension; its own sitemap lists 32,286 URLs and every one is a /market-share technographics page last modified 2021-04-21, with no developer, docs, or API page anywhere in it, and the live api.datanyze.com backend serves the extension only (every probed path returns a NestJS 404 and no specification).
  evidence:
  - status: 200
    url: https://www.datanyze.com/sitemap-index-1.xml
  - status: 404
    url: https://api.datanyze.com/openapi.json
  - status: 404
    url: https://api.datanyze.com/.well-known/agent-card.json
  - status: 404
    url: https://www.datanyze.com/.well-known/security.txt
  - status: 403
    url: https://www.datanyze.com/pricing
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Datanyze is a sales intelligence and technographic data provider owned by ZoomInfo. It offers a free browser (Chrome) extension that surfaces business contact information — work email addresses, direct-dial and mobile phone numbers, and company firmographics — for prospects on LinkedIn profiles and company websites. Datanyze pioneered "technographics," the practice of tracking the web technologies and software a company uses to power targeted B2B sales and marketing outreach. ZoomInfo acquired Datanyze in 2018 to deliver real-time technographic data to its customers. No public developer API is currently documented; this profile captures the company's discoverable web and security surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/datanyze.png
layout: provider
modified: '2026-10-06'
name: Datanyze *
nav: Providers
network: true
overview: Datanyze * is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Sales Intelligence, Technographics, and Data Enrichment.
plans:
- name: Datanyze * Plans Pricing
  plan_count: 0
  slug: datanyze-plans-pricing
random_paper: 24
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.67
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
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/datanyze/datanyze-2026-07-25T211344.png
security:
- kind: domain-security
  name: Datanyze * Domain Security
  slug: datanyze-domain-security
  summary_line: TLSv1.3 · DMARC
slug: datanyze
tags:
- Company
- Enterprise
- Sales Intelligence
- Technographics
- Data Enrichment
- Lead Generation
- Contact Data
- Marketing
- B2B
- Prospecting
website: https://www.datanyze.com/
---
