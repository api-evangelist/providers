---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: Mantrabio provides biotechnology services and products; API documentation is listed but no machine‑readable contract was found.
  name: Mantrabio API
  slug: mantrabio-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/mantrabio/plans/mantrabio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mantrabio-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/mantrabio/hosts/mantrabio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mantrabio-hosts.yml
- group: other
  href: https://artifacts.apis.io/mantrabio/vendors/mantrabio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mantrabio-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mantrabio.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mantrabio.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mantrabio.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.mantrabio.com/web/login
- group: company
  title: ''
  type: Blog
  url: https://www.mantrabio.com/blog/90
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mantrabio
- group: auth
  href: https://artifacts.apis.io/mantrabio/security/mantrabio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mantrabio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mantrabio.com
- group: company
  title: ''
  type: AboutUs
  url: https://www.mantrabio.com/about-us
coverage:
  checked: '2026-12-15'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.mantrabio.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: Mantrabio is a biotechnology company focused on molecular nanotechnology and translational research. It explores interdisciplinary approaches combining molecular engineering, nanoscale material design, and biological systems analysis to develop advanced therapeutic strategies and biomedical innovations. The organization offers services, courses, and a shop related to its scientific research and applications.
image: https://www.mantrabio.com/web/image/website/51/logo?unique=a3c244b
layout: provider
modified: '2026-12-15'
name: Mantrabio
nav: Providers
network: true
overview: 'Mantrabio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Molecular Nanotechnology, Translational Research, Biomedical Innovation, and Research Services.


  Mantrabio''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Mantrabio Plans Pricing
  plan_count: 1
  slug: mantrabio-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 17.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.28
  coverage:
    artifact_dirs: 8
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mantrabio Domain Security
  slug: mantrabio-domain-security
  summary_line: TLSv1.3
slug: mantrabio
tags:
- Biotechnology
- Molecular Nanotechnology
- Translational Research
- Biomedical Innovation
- Research Services
website: https://www.mantrabio.com
---
