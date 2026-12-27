---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: API for Mirror Physics AI platform Axon, providing tools for molecular design and predictive modeling.
  name: Mirror Physics API
  slug: mirror-physics-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/mirror-physics/plans/mirror-physics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mirror-physics-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.mirrorphysics.com/security
- group: agent
  href: https://artifacts.apis.io/mirror-physics/llms/mirror-physics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mirror-physics-llms.txt
- group: other
  href: https://artifacts.apis.io/mirror-physics/hosts/mirror-physics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mirror-physics-hosts.yml
- group: other
  href: https://artifacts.apis.io/mirror-physics/vendors/mirror-physics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mirror-physics-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.mirrorphysics.com/
- group: auth
  href: https://artifacts.apis.io/mirror-physics/security/mirror-physics-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mirror-physics-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mirror-physics/security/mirror-physics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mirror-physics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mirrorphysics.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://axon.mirrorphysics.com/
- group: docs
  title: ''
  type: APIReference
  url: https://axon.mirrorphysics.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mirrorphysics.com/use-case-examples
- group: operate
  title: ''
  type: Support
  url: https://www.mirrorphysics.com/security
- group: company
  title: ''
  type: Blog
  url: https://www.mirrorphysics.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mirrorphysics.com/pricing
coverage:
  checked: '2026-12-22'
  detail: Documentation pages return JavaScript challenge pages preventing machine-readable spec extraction.
  evidence:
  - status: 200
    url: https://docs.axon.mirrorphysics.com/auth/sign-in
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-21'
description: Mirror Physics accelerates drug discovery using its AI platform Axon, offering tools for molecular design, conformer generation, docking, and predictive modeling. The company provides a unified interface for scientists to integrate their data and workflows, aiming to speed up the development of new medicines. With a focus on enterprise-grade security and compliance, Mirror Physics serves pharmaceutical and biotech organizations seeking to enhance research efficiency through artificial intelligence.
image: https://8b0b0432.website-v1-avj.pages.dev/mirror-axon-share-v3.png
layout: provider
modified: '2026-12-21'
name: Mirror Physics
nav: Providers
network: true
overview: 'Mirror Physics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Drug Discovery, Artificial Intelligence, Preclinical, and Computational Chemistry.


  Mirror Physics'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Mirror Physics Plans Pricing
  plan_count: 3
  slug: mirror-physics-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    base: 23.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.44
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mirror Physics Domain Security
  slug: mirror-physics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Mirror Physics Trust Center
  slug: mirror-physics-trust-center
  summary_line: SOC 2, ISO 27001
slug: mirror-physics
tags:
- Drug Discovery
- Artificial Intelligence
- Preclinical
- Computational Chemistry
website: https://www.mirrorphysics.com/
---
