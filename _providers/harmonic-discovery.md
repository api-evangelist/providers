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
  href: https://artifacts.apis.io/harmonic-discovery/hosts/harmonic-discovery-hosts.yml
  title: ''
  type: Hosts
  url: hosts/harmonic-discovery-hosts.yml
- group: other
  href: https://artifacts.apis.io/harmonic-discovery/vendors/harmonic-discovery-vendors.yml
  title: ''
  type: Vendors
  url: vendors/harmonic-discovery-vendors.yml
- group: auth
  href: https://artifacts.apis.io/harmonic-discovery/security/harmonic-discovery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harmonic-discovery-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://harmonicdiscovery.com/
- group: other
  title: ''
  type: Leadership
  url: https://harmonicdiscovery.com/team
- group: company
  title: ''
  type: Careers
  url: https://harmonicdiscovery.com/careers
- group: company
  title: ''
  type: Partnerships
  url: https://harmonicdiscovery.com/partnerships
- group: company
  title: ''
  type: Newsroom
  url: https://news.harmonicdiscovery.com/
coverage:
  checked: '2026-12-16'
  detail: harmonicdiscovery.com's sitemap lists only marketing pages plus a Kanopy Designer beta early-access form, its GitHub org harmonic-discovery holds four research-code repos with no OpenAPI, AsyncAPI, GraphQL, proto or WSDL file, and /openapi.json, /api and /docs all return 404.
  evidence:
  - status: 200
    url: https://harmonicdiscovery.com/
  - status: 200
    url: https://harmonicdiscovery.com/sitemap.xml
  - status: 200
    url: https://harmonicdiscovery.com/kanopy-designer-sign-up
  - status: 404
    url: https://harmonicdiscovery.com/openapi.json
  - status: 404
    url: https://harmonicdiscovery.com/api
  - status: 404
    url: https://harmonicdiscovery.com/docs
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: 'Harmonic Discovery Inc is a Y Combinator-backed drug discovery company that uses machine learning and a generative chemistry platform to engineer medicines with precision pharmacology: tuning out toxic off-target (anti-target) interactions and tuning in beneficial secondary targets, with a focus on kinase bioactivity prediction and protein structure. It has offices in New York, Helsinki and Tucson. The company does not publish a public API or developer portal.'
image: https://cdn.prod.website-files.com/6314dde9f4c52f67dd08b159/631757448f20f3eb60557584_webclip.jpg
layout: provider
modified: '2026-12-16'
name: Harmonic Discovery
nav: Providers
network: true
overview: Harmonic Discovery is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drug Discovery, Machine Learning, Biotechnology, and Pharmaceuticals.
plans:
- name: Harmonic Discovery Plans Pricing
  plan_count: 0
  slug: harmonic-discovery-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Harmonic Discovery Rate Limits
  slug: harmonic-discovery-rate-limits
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.88
      facet: regulatory
      mean: 15.1
      score: 2.6
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.31
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Harmonic Discovery Domain Security
  slug: harmonic-discovery-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: harmonic-discovery
tags:
- Company
- Drug Discovery
- Machine Learning
- Biotechnology
- Pharmaceuticals
- Generative Chemistry
- Precision Pharmacology
website: https://harmonicdiscovery.com/
---
