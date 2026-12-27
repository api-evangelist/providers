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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/trytrellis-co/vendors/trytrellis-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trytrellis-co-vendors.yml
- group: other
  href: https://artifacts.apis.io/trytrellis-co/hosts/trytrellis-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trytrellis-co-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://www.trytrellis.co/
- group: auth
  href: https://artifacts.apis.io/trytrellis-co/security/trytrellis-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trytrellis-co-domain-security.yml
coverage:
  checked: '2026-10-24'
  detail: The domain trytrellis.co redirects to an unrelated gaming site with no API documentation.
  evidence:
  - status: 200
    url: https://trytrellis.co
  reason: not-a-software-company
  state: none
created: '2026-10-24'
description: Trellis provides a low-code platform that enables businesses to build, integrate, and automate workflows across various services. The platform offers a visual interface, pre-built connectors, and robust API management tools, allowing developers to create custom integrations quickly. Backed by General Catalyst, Trellis focuses on simplifying complex data pipelines and enhancing operational efficiency for enterprises across multiple industries.
image: https://miradasqueimpactan.com.co/wp-content/uploads/2026/06/sunwin-danh-gia-toan-dien-cong-game-giai-tri-hang-dau-2026.webp
layout: provider
modified: '2026-10-24'
name: Trellis
nav: Providers
network: true
overview: Trellis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Low-Code, Integration, Automation, and Enterprise.
random_paper: 13
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.77
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trytrellis-co/trytrellis-co-2026-11-03T145207.png
security:
- kind: domain-security
  name: Trellis Domain Security
  slug: trytrellis-co-domain-security
  summary_line: TLSv1.3 · HSTS
slug: trytrellis-co
tags:
- Company
- Low-Code
- Integration
- Automation
- Enterprise
website: https://www.trytrellis.co/
---
