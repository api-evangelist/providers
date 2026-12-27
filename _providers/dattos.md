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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation is available at the help site, but no machine‑readable contract was found.
  name: Dattos API
  slug: dattos-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/dattos/llms/dattos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dattos-llms.txt
- group: agent
  href: https://artifacts.apis.io/dattos/well-known/dattos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dattos-well-known.yml
- group: other
  href: https://artifacts.apis.io/dattos/hosts/dattos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dattos-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://help.dattos.com.br/
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.dattos.com.br/changelog
- group: auth
  href: https://artifacts.apis.io/dattos/security/dattos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dattos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dattos.com.br
- group: docs
  title: ''
  type: Documentation
  url: https://www.dattos.com.br/es/
- group: company
  title: ''
  type: About
  url: https://www.dattos.com.br/es/a-empresa/
- group: company
  title: ''
  type: Blog
  url: https://www.dattos.com.br/es/blog/
- group: company
  title: ''
  type: Careers
  url: https://www.dattos.com.br/es/carreiras/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.dattos.com.br
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Dattos provides a cloud‑based platform that automates financial reconciliation, task management, tax calculations and back‑office processes for Brazilian financial institutions and payment companies. Their solution streamlines accounting, treasury, fiscal and compliance operations, offering customizable workflows and integration capabilities to improve efficiency and reduce manual effort.
image: https://www.dattos.com.br/wp-content/uploads/2024/09/Dattos-SEO-Image.png
layout: provider
modified: '2026-11-30'
name: Dattos
nav: Providers
network: true
overview: 'Dattos is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Automation, Reconciliation, Brazil, and Software-as-a-Service.


  Dattos'' developer surface includes support, changelog, documentation, engineering blog, and 7 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 11.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.45
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dattos Domain Security
  slug: dattos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dattos
tags:
- Finance
- Automation
- Reconciliation
- Brazil
- Software-as-a-Service
- Company
website: https://www.dattos.com.br
---
