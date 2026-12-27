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
- description: Hypar provides a cloud-based platform for space planning and architectural programming via its API. Documentation is available at the Hypar Docs site.
  name: Hypar API
  slug: hypar-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/hypar/plans/hypar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hypar-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hypar/changelog/hypar-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hypar-changelog.yml
- group: agent
  href: https://artifacts.apis.io/hypar/llms/hypar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hypar-llms.txt
- group: other
  href: https://artifacts.apis.io/hypar/hosts/hypar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hypar-hosts.yml
- group: other
  href: https://artifacts.apis.io/hypar/vendors/hypar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hypar-vendors.yml
- group: build
  href: https://artifacts.apis.io/hypar/packages/hypar-packages.yml
  title: ''
  type: SDKs
  url: packages/hypar-packages.yml
- group: build
  href: https://artifacts.apis.io/hypar/packages/hypar-packages.yml
  title: ''
  type: Packages
  url: packages/hypar-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://hypar.io/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hypar.io/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://dev.hypar.io/
- group: auth
  href: https://artifacts.apis.io/hypar/security/hypar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hypar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hypar.io/
coverage:
  checked: '2026-12-04'
  detail: Docs site renders via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.hypar.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-03'
description: Hypar provides a cloud-based platform for space planning and architectural programming, enabling designers, architects, and engineers to collaboratively create, test, and iterate building layouts. The service offers tools for rapid design options, client engagement, and integration with Revit, supporting use cases across healthcare, workplace, and residential projects. Hypar’s mission is to accelerate early‑stage design conversations and improve outcomes for built environments.
image: https://hypar.io/og-image.png
layout: provider
modified: '2026-12-03'
name: Hypar
nav: Providers
network: true
overview: 'Hypar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Architecture, Design, Collaboration, Cloud, and Space Planning.


  Hypar''s developer surface includes changelog, pricing, getting-started guide, documentation, and 8 more developer resources.'
plans:
- name: Hypar Plans Pricing
  plan_count: 3
  slug: hypar-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 17.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.34
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hypar/hypar-2026-12-08T215620.png
security:
- kind: domain-security
  name: Hypar Domain Security
  slug: hypar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hypar
tags:
- Architecture
- Design
- Collaboration
- Cloud
- Space Planning
website: https://hypar.io/
---
