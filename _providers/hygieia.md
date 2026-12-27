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
  href: https://artifacts.apis.io/hygieia/hosts/hygieia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hygieia-hosts.yml
- group: other
  href: https://artifacts.apis.io/hygieia/vendors/hygieia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hygieia-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hygieia/security/hygieia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hygieia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hygieia.io
- group: company
  title: ''
  type: Blog
  url: https://www.hygieia.io/new-blog-1
- group: operate
  title: ''
  type: Contact
  url: https://www.hygieia.io/contact
- group: company
  title: ''
  type: AboutUs
  url: https://www.hygieia.io/about-me
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.hygieia.io
  - status: 403
    url: https://equityzen.com/company/hygieia
  reason: no-developer-program
  state: none
created: '2026-12-03'
description: Hygieia is a center for functional and ancestral medicine offering a multidisciplinary approach to health. It provides personalized functional medicine consultations, preventative health planning, and integrative care focusing on the whole person—mind, body, and soul. The team emphasizes compassionate, comprehensive evaluations and evidence‑based lifestyle interventions to help patients achieve lasting wellness.
image: http://static1.squarespace.com/static/5885702715d5dbbc793ae015/t/58a86eb15016e11d7e502080/1487433393674/hygieia-logo.png?format=1500w
layout: provider
modified: '2026-12-03'
name: Hygieia
nav: Providers
network: true
overview: 'Hygieia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Functional Medicine, Ancestral Medicine, Wellness, and Healthcare.


  Hygieia''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.74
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hygieia/hygieia-2026-12-08T215601.png
security:
- kind: domain-security
  name: Hygieia Domain Security
  slug: hygieia-domain-security
  summary_line: TLSv1.3 · HSTS
slug: hygieia
tags:
- Health
- Functional Medicine
- Ancestral Medicine
- Wellness
- Healthcare
website: https://www.hygieia.io
---
