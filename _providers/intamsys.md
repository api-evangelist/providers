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
- description: Intamsys provides cloud‑based APIs for production‑scale additive manufacturing workflows, but no machine‑readable contract was discovered.
  name: Intamsys API
  slug: intamsys-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/intamsys/changelog/intamsys-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/intamsys-changelog.yml
- group: other
  href: https://artifacts.apis.io/intamsys/hosts/intamsys-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intamsys-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.intamsys.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.intamsys.com/News
- group: company
  title: ''
  type: Blog
  url: https://blog.intamsys.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.intamsys.com/
- group: auth
  href: https://artifacts.apis.io/intamsys/security/intamsys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intamsys-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.intamsys.com
coverage:
  checked: '2026-12-04'
  detail: Help Center pages require JavaScript rendering and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://help.intamsys.com/en/home
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: INTAMSYS Technology Co. Ltd. designs and manufactures industrial-grade FFF 3D printers, high‑performance filaments, and software solutions for additive manufacturing. Serving sectors such as aerospace, automotive, medical, and education, the company provides turnkey printing services, material engineering, and cloud‑based APIs for production‑scale additive manufacturing workflows.
image: https://www.intamsys.com/uploads/upload/images/20240723/40fb09c8956c49b221f81fa60afc18a4.png
layout: provider
modified: '2026-12-04'
name: Intamsys
nav: Providers
network: true
overview: 'Intamsys is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include 3D Printing, Industrial Equipment, Filaments, and Software.


  Intamsys'' developer surface includes changelog, engineering blog, documentation, and 5 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 9.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.41
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intamsys/intamsys-2026-12-08T220859.png
security:
- kind: domain-security
  name: Intamsys Domain Security
  slug: intamsys-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: intamsys
tags:
- 3D Printing
- Industrial Equipment
- Filaments
- Software
website: https://www.intamsys.com
---
