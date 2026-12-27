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
api_count: 1
apis:
- description: Developer portal for Yoga-Ausbildungen offering information about training programs and enrollment APIs.
  name: Yoga-Ausbildungen API
  slug: yoga-ausbildungen-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/yogaausbildungen-com/llms/yogaausbildungen-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yogaausbildungen-com-llms.txt
- group: other
  href: https://artifacts.apis.io/yogaausbildungen-com/hosts/yogaausbildungen-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yogaausbildungen-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/yogaausbildungen-com/vendors/yogaausbildungen-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yogaausbildungen-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.yogaausbildungen.com/
- group: auth
  href: https://artifacts.apis.io/yogaausbildungen-com/security/yogaausbildungen-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yogaausbildungen-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yogaausbildungen.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yogaausbildungen.com/datenschutz
coverage:
  checked: '2026-11-29'
  detail: The provider's developer portal at https://dev.yogaausbildungen.com/ contains only marketing pages and no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://dev.yogaausbildungen.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Yoga-Ausbildungen provides certified yoga teacher training programs across Germany, offering a variety of formats such as full-time, weekend, intensive, online, hybrid, and retreat options. The platform lists over 200 training courses, detailing hours, certification bodies, and eligibility for educational leave. It serves aspiring yoga instructors seeking recognized qualifications and professional development in diverse yoga styles.
image: https://yogaausbildungen.com/assets/yoga-training-de/og.png?v=4b5ac667e259
layout: provider
modified: '2026-11-28'
name: Yoga-Ausbildungen
nav: Providers
network: true
overview: 'Yoga-Ausbildungen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Yoga, Education, Training, and Germany.


  Yoga-Ausbildungen''s developer surface includes documentation and 6 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.99
      facet: regulatory
      mean: 18.4
      score: 5.1
      weight: 0.15
    base: 9.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.99
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Yoga-Ausbildungen Domain Security
  slug: yogaausbildungen-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: yogaausbildungen-com
tags:
- Company
- Yoga
- Education
- Training
- Germany
website: https://yogaausbildungen.com/
---
