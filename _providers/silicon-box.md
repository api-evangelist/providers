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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/silicon-box/security/silicon-box-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silicon-box-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.silicon-box.com/
- group: company
  title: ''
  type: About
  url: https://www.silicon-box.com/about
- group: other
  title: ''
  type: Services
  url: https://www.silicon-box.com/services
- group: company
  title: ''
  type: Blog
  url: https://www.silicon-box.com/newsroom
- group: operate
  title: ''
  type: Support
  url: https://www.silicon-box.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.silicon-box.com/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://www.silicon-box.com/careers
- group: agent
  href: https://artifacts.apis.io/silicon-box/llms/silicon-box-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/silicon-box-llms.txt
- group: other
  href: https://artifacts.apis.io/silicon-box/well-known/silicon-box-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/silicon-box-robots.txt
- group: other
  href: https://artifacts.apis.io/silicon-box/privacy/silicon-box-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/silicon-box-privacy-policy.yml
coverage:
  checked: '2026-08-27'
  detail: Silicon Box is a chiplet advanced-packaging foundry whose product is physically manufactured silicon — its entire 47-URL sitemap is corporate marketing (services, newsroom, careers, virtual factory) with no developer, docs or API section, and no api./developer./docs./portal. subdomain resolves at all.
  evidence:
  - status: 200
    url: https://www.silicon-box.com/sitemap.xml
  - status: 404
    url: https://www.silicon-box.com/openapi.json
  - status: 404
    url: https://www.silicon-box.com/api-docs
  - status: 404
    url: https://www.silicon-box.com/docs
  - status: 404
    url: https://www.silicon-box.com/graphql
  - status: 404
    url: https://www.silicon-box.com/.well-known/agent-card.json
  - status: 200
    url: https://www.silicon-box.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-08-27'
description: 'Silicon Box Pte Ltd is an independent advanced semiconductor packaging and chiplet integration company headquartered in Tampines, Singapore, founded in 2021 by Byung Joon Han, Sehat Sutardja and Weili Dai. It operates a $2B panel-level packaging foundry and provides the back-end interconnection infrastructure that makes chiplet adoption practical — from early design collaboration through final manufacture and test — functioning as an OSAT with an added design-consulting practice. It has shipped over 500 million units at high yield, joined the imec Automotive Chiplet Program, and is building a second €3.2B facility in Novara, Piedmont, Italy. Silicon Box is a semiconductor manufacturer, not a software vendor: it publishes no developer program, no API documentation and no machine-readable API contract. See x-coverage below for the measured basis of that statement.'
image: https://lirp.cdn-website.com/68ddebd6/dms3rep/multi/opt/ENG20230714_130004-1920w.jpg
layout: provider
modified: '2026-08-27'
name: Silicon Box
nav: Providers
network: true
overview: 'Silicon Box is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Semiconductors, Chiplets, Advanced Packaging, Manufacturing, and Hardware.


  Silicon Box''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.29
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 8.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/silicon-box/silicon-box-2026-09-02T155456.png
security:
- kind: domain-security
  name: Silicon Box Domain Security
  slug: silicon-box-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: silicon-box
tags:
- Semiconductors
- Chiplets
- Advanced Packaging
- Manufacturing
- Hardware
- Foundry
- Singapore
- Company
website: https://www.silicon-box.com/
---
