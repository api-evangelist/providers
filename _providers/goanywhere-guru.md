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
- group: agent
  href: https://artifacts.apis.io/goanywhere-guru/llms/goanywhere-guru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goanywhere-guru-llms.txt
- group: other
  href: https://artifacts.apis.io/goanywhere-guru/hosts/goanywhere-guru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goanywhere-guru-hosts.yml
- group: other
  href: https://artifacts.apis.io/goanywhere-guru/vendors/goanywhere-guru-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goanywhere-guru-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goanywhere.guru/terms
- group: operate
  title: ''
  type: Support
  url: https://goanywhere.guru/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goanywhere.guru/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://goanywhere.guru/guides
- group: company
  title: ''
  type: Blog
  url: https://goanywhere.guru/blog
- group: auth
  href: https://artifacts.apis.io/goanywhere-guru/security/goanywhere-guru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goanywhere-guru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goanywhere.guru/
coverage:
  checked: '2026-11-10'
  detail: API host https://api.goanywhere.guru/ returned no usable response, and no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found despite probing common spec paths.
  evidence:
  - status: 0
    url: https://api.goanywhere.guru/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: Go Anywhere provides a mentoring platform for students preparing for overseas university admissions, offering verified mentors to compare and receive personalized guidance on application strategies, essays, extracurriculars, research, and subject learning through 1:1 sessions. The service supports preparation for US, UK and other international universities, aiming to improve admission success rates with expert mentorship and tailored support.
image: https://goanywhere.guru/logo.png
layout: provider
modified: '2026-11-10'
name: Go Anywhere
nav: Providers
network: true
overview: 'Go Anywhere is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Mentoring, Admissions, International, and Platform.


  Go Anywhere''s developer surface includes support, documentation, engineering blog, and 7 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 12.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.88
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goanywhere-guru/goanywhere-guru-2026-12-08T212631.png
security:
- kind: domain-security
  name: Go Anywhere Domain Security
  slug: goanywhere-guru-domain-security
  summary_line: TLSv1.3 · HSTS
slug: goanywhere-guru
tags:
- Education
- Mentoring
- Admissions
- International
- Platform
- Company
website: https://goanywhere.guru/
---
