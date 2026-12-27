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
  href: https://artifacts.apis.io/gen1e-lifesciences/hosts/gen1e-lifesciences-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gen1e-lifesciences-hosts.yml
- group: other
  href: https://artifacts.apis.io/gen1e-lifesciences/vendors/gen1e-lifesciences-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gen1e-lifesciences-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gen1e-lifesciences/security/gen1e-lifesciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gen1e-lifesciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gen1e.com
- group: company
  title: ''
  type: About
  url: https://www.gen1e.com/about
- group: company
  title: ''
  type: Newsroom
  url: https://www.gen1e.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.gen1e.com/contact
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/gen1elifesci
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gen1e-lifesciences
coverage:
  checked: '2026-12-16'
  detail: gen1e.com is a Webflow marketing site for a clinical-stage biotech whose nav (about, pipeline, platform, ARDS, news, partners, contact) has no developer, API or docs section, /api and /developers return 404, and no contract was found on www.gen1e.com or api.gen1e.com.
  evidence:
  - status: 200
    url: https://www.gen1e.com
  - status: 404
    url: https://www.gen1e.com/api
  - status: 404
    url: https://www.gen1e.com/developers
  - status: 404
    url: https://www.gen1e.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: GEn1E Lifesciences Inc. is a clinical-stage, Y Combinator-backed biotechnology company developing first-in-class precision therapies for inflammatory and rare diseases. Its lead p38α:MK2 dual signal modulator GEn-1124 is in a Phase 2 study for acute respiratory distress syndrome (ARDS), alongside oral programs for chronic and rare indications (including Duchenne muscular dystrophy) and next-generation ERK 1/2 modulators, developed with an AI-driven endotyping platform. The company publishes no public API or developer documentation.
image: https://cdn.prod.website-files.com/65771d5bbe02e3b5de647e13/65784e021a7598090c92d980_GEn1E%20Web%20bg.png
layout: provider
modified: '2026-12-16'
name: GEn1E Lifesciences
nav: Providers
network: true
overview: 'GEn1E Lifesciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Drug Development, and Clinical Trials.


  GEn1E Lifesciences'' developer surface includes support and 8 more developer resources.'
plans:
- name: GEn1E Lifesciences Plans Pricing
  plan_count: 0
  slug: gen1e-lifesciences-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: GEn1E Lifesciences Rate Limits
  slug: gen1e-lifesciences-rate-limits
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 12.1
      score: 1.1
      weight: 0.15
    base: 5.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.29
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GEn1E Lifesciences Domain Security
  slug: gen1e-lifesciences-domain-security
  summary_line: TLSv1.3 · HSTS
slug: gen1e-lifesciences
tags:
- Company
- Biotechnology
- Life Sciences
- Drug Development
- Clinical Trials
- Rare Disease
- Artificial Intelligence
website: https://www.gen1e.com
---
