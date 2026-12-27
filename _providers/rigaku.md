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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/rigaku/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/rigaku/hosts/rigaku-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rigaku-hosts.yml
- group: other
  href: https://artifacts.apis.io/rigaku/vendors/rigaku-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rigaku-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rigaku.com/terms
- group: operate
  title: ''
  type: Support
  url: https://rigaku.com/products/handheld-raman/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rigaku.com/privacy-gdpr?hsLang=en
- group: company
  title: ''
  type: Blog
  url: https://rigaku.com/products/crystallography/learning/blog
- group: auth
  href: https://artifacts.apis.io/rigaku/security/rigaku-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rigaku-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rigaku.com
coverage:
  checked: '2026-12-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.rigaku.com/openapi.json
  - status: 404
    url: https://rigaku.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Rigaku is a global provider of analytical instrumentation and solutions, offering a wide range of products such as X‑ray diffraction, XRF spectrometers, handheld Raman devices, and semiconductor metrology tools. The company serves industries including pharmaceuticals, materials science, and electronics, delivering advanced technologies for research, quality control, and manufacturing. Rigaku’s platforms enable precise material characterization, process monitoring, and data‑driven insights, supporting both laboratory and production environments.
image: https://rigaku.com/hubfs/2024%20Rigaku%20Global%20Site/Home/Hero%20images/hero_jp_final_1200x627.jpg
layout: provider
modified: '2026-12-15'
name: Rigaku
nav: Providers
network: true
overview: 'Rigaku is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Instrumentation, Materials Science, and Pharmaceuticals.


  Rigaku''s developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 10.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.36
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rigaku Domain Security
  slug: rigaku-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rigaku
tags:
- Company
- Analytics
- Instrumentation
- Materials Science
- Pharmaceuticals
website: https://rigaku.com
---
