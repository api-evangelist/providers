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
  href: https://artifacts.apis.io/stratumai/hosts/stratumai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stratumai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/stratumai/security/stratumai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stratumai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stratum.gs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stratum.gs/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stratum.gs/privacy
- group: other
  title: ''
  type: Leadership
  url: https://stratum.gs/our-team
- group: operate
  title: ''
  type: Contact
  url: https://stratum.gs/contact
- group: company
  title: ''
  type: Careers
  url: https://stratum.gs/careers
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://stratum.gs/privacy
coverage:
  checked: '2026-12-23'
  detail: Stratum AI's site (stratum.ai redirects to stratum.gs) is a sales-led Webflow site for its SAIGE and CoreIQ mining-modelling services with Request a Demo and Get in touch calls to action, and its sitemap, FAQ and technology pages carry no API, developer docs, SDK or MCP server, while contract discovery on api.stratum.ai and api.stratum.gs found nothing.
  evidence:
  - status: 200
    url: https://www.stratum.ai
  - status: 200
    url: https://stratum.gs/sitemap.xml
  - status: 200
    url: https://stratum.gs/faq
  - status: 404
    url: https://stratum.gs/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Stratum AI provides AI‑driven resource modeling solutions for the mining industry. Its technology supports resource, grade control, geometallurgical and geotechnical models, using high‑density multivariate geostatistical data to improve decision‑making during production and brownfield expansion. The company works with mining operators to increase mined grade, improve drill targeting and reduce waste.
layout: provider
modified: '2026-12-23'
name: Stratum AI
nav: Providers
network: true
overview: Stratum AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mining, Resource Modeling, Geostatistics, Grade Control, and Geotechnical.
random_paper: 26
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 8.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.77
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stratum AI Domain Security
  slug: stratumai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: stratumai
tags:
- Mining
- Resource Modeling
- Geostatistics
- Grade Control
- Geotechnical
website: https://stratum.gs
---
