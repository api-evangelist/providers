---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://tubemogul.com/'', ''status'': 301, ''note'': ''declared website redirects to https://advertising.adobe.com/auth/login — a different registrable domain (tubemogul.com -> adobe.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: other
  title: Adobe
  type: ParentCompany
  url: https://apis.io/providers/adobe/
- group: auth
  href: https://artifacts.apis.io/tubemogul/security/tubemogul-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tubemogul-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tubemogul.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tubemogul
- group: build
  href: https://artifacts.apis.io/tubemogul/packages/tubemogul-packages.yml
  title: ''
  type: Packages
  url: packages/tubemogul-packages.yml
coverage:
  checked: '2026-08-13'
  detail: TubeMogul was absorbed into Adobe Advertising Cloud after the 2016 acquisition — tubemogul.com now 301s to advertising.adobe.com/auth/login, and the old Ad Platform API host api.tubemogul.com answers HTTP 503 "No server is available to handle this request." on every path, so the API tier has no backend left to document.
  evidence:
  - status: 301
    url: https://tubemogul.com/
  - status: 503
    url: https://api.tubemogul.com/openapi.json
  - status: 503
    url: https://api.tubemogul.com/.well-known/agent-card.json
  - status: 404
    url: https://www.tubemogul.com/.well-known/security.txt
  - status: 404
    url: https://www.tubemogul.com/llms.txt
  reason: defunct
  state: none
created: '2026-07-17'
description: TubeMogul was an independent video advertising software platform — a demand-side platform for planning, buying, measuring and optimizing programmatic brand video campaigns across desktop, mobile, connected TV and out-of-home. Founded 2006 in Emeryville, California, it IPO'd on NASDAQ in 2014 and was acquired by Adobe in 2016, then folded into Adobe Advertising Cloud. It ran an Ad Platform API at api.tubemogul.com for partner reporting and campaign management; that host is now dark and no independent developer surface remains.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tubemogul.png
layout: provider
modified: '2026-08-13'
name: TubeMogul
nav: Providers
network: true
overview: TubeMogul is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Advertising, Video Advertising, and DSP.
random_paper: 20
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
    artifact_dirs: 6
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
screenshot: https://apis.io/screenshots/tubemogul/tubemogul-2026-09-02T164451.png
security:
- kind: domain-security
  name: TubeMogul Domain Security
  slug: tubemogul-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: tubemogul
tags:
- Company
- Marketing
- Advertising
- Video Advertising
- DSP
- Programmatic Advertising
- AdTech
- Acquired
website: https://tubemogul.com/
---
