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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/xenomenergy/llms/xenomenergy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xenomenergy-llms.txt
- group: other
  href: https://artifacts.apis.io/xenomenergy/hosts/xenomenergy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xenomenergy-hosts.yml
- group: other
  href: https://artifacts.apis.io/xenomenergy/vendors/xenomenergy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/xenomenergy-vendors.yml
- group: auth
  href: https://artifacts.apis.io/xenomenergy/security/xenomenergy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xenomenergy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.xenomenergy.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.xenomenergy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xenomenergy.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xenomenergy/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/XenomEnergy
coverage:
  checked: '2026-12-25'
  detail: www.xenomenergy.com is a single-page marketing site (sitemap lists only /, /privacy and /terms) that links no API, developer portal or documentation, and pre-flight probes of api.xenomenergy.com, www.xenomenergy.com and xenomenergy.com found no OpenAPI, AsyncAPI, GraphQL or MCP surface.
  evidence:
  - status: 200
    url: https://www.xenomenergy.com/
  - status: 200
    url: https://www.xenomenergy.com/sitemap.xml
  - status: 200
    url: https://www.xenomenergy.com/terms
  reason: no-developer-program
  state: none
created: '2026-12-25'
description: Xenom Energy is a Nairobi, Kenya based energy company, established in 2019, that is digitizing Africa's energy industry with a B2B energy marketplace platform giving businesses easy access to fossil fuels, renewable energy, LPG, lubricants and electricity solutions. Alongside the marketplace it runs an end-to-end supply chain covering importation, distribution, warehousing and marketing, with branches across Kenya, Uganda, Tanzania, DR Congo, Rwanda and South Sudan. It publishes no public API or developer documentation on its website.
image: https://xenomenergy.com/images/og-image.jpg
layout: provider
modified: '2026-12-25'
name: Xenom Energy
nav: Providers
network: true
overview: Xenom Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, B2B Marketplace, Fuel Distribution, and Renewable Energy.
plans:
- name: Xenom Energy Plans Pricing
  plan_count: 0
  slug: xenomenergy-plans-pricing
random_paper: 1
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 13.2
      score: 7.2
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.04
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Xenom Energy Domain Security
  slug: xenomenergy-domain-security
  summary_line: TLSv1.3 · HSTS
slug: xenomenergy
tags:
- Company
- Energy
- B2B Marketplace
- Fuel Distribution
- Renewable Energy
- Africa
- Supply Chain
website: https://www.xenomenergy.com/
---
