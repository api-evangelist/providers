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
- group: other
  href: https://artifacts.apis.io/wanda/hosts/wanda-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wanda-hosts.yml
- group: auth
  href: https://artifacts.apis.io/wanda/security/wanda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wanda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wanda-group.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dalian-wanda-group
- group: operate
  title: ''
  type: Contact
  url: https://www.wanda-group.com/aboutwanda/contactus/
coverage:
  checked: '2026-12-24'
  detail: Dalian Wanda Group is a property, tourism and entertainment conglomerate whose English (www.wanda-group.com) and Chinese (www.wanda.cn) corporate sites carry news and company profile pages only, with no developer portal, API documentation, llms.txt or OpenAPI on either host.
  evidence:
  - status: 200
    url: https://www.wanda-group.com/
  - status: 200
    url: https://www.wanda-group.com/aboutwanda/Technology/
  - status: 200
    url: https://www.wanda.cn/
  - status: 404
    url: https://www.wanda.cn/openapi.json
  - status: 404
    url: https://www.wanda-group.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Dalian Wanda Group (大连万达集团股份有限公司) is a Chinese private conglomerate founded in 1988 and headquartered in Beijing, operating Wanda Plazas commercial property management, cultural tourism, hotels, cinemas and sports businesses, with overseas holdings that have included Hoyts, Legendary Entertainment, Infront Sports & Media and Sunseeker. Its corporate sites publish news and company information only; no public developer program, API documentation or machine-readable API contract was found.
layout: provider
modified: '2026-12-24'
name: Wanda Group
nav: Providers
network: true
overview: Wanda Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Conglomerate, Commercial Real Estate, Cultural Tourism, and Entertainment.
random_paper: 3
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.41
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wanda Group Domain Security
  slug: wanda-domain-security
  summary_line: no transport/DNS hardening detected
slug: wanda
tags:
- Company
- Conglomerate
- Commercial Real Estate
- Cultural Tourism
- Entertainment
- China
website: https://www.wanda-group.com/
---
