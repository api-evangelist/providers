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
- description: Phospholutions provides a developer portal for its RhizoSorb technology and sustainability solutions, but no machine‑readable OpenAPI/GraphQL spec is publicly available.
  name: Phospholutions API
  slug: phospholutions-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/phospholutions/hosts/phospholutions-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/phospholutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/phospholutions/vendors/phospholutions-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/phospholutions-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.phospholutions.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.phospholutions.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.phospholutions.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://www.phospholutions.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.phospholutions.com/blog/luxury-consumption
- group: auth
  href: https://artifacts.apis.io/phospholutions/security/phospholutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phospholutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.phospholutions.com/
created: '2026-12-18'
description: Phospholutions is a global company focused on enhancing phosphorus use efficiency across the agricultural supply chain. It provides technology, consulting, and data-driven solutions to help manufacturers, retailers, growers, and other stakeholders reduce phosphorus waste, improve fertilizer performance, and meet sustainability goals. The firm offers services such as rhizosorb technology, sustainability performance tracking, and regulatory guidance, aiming to promote responsible phosphorus management worldwide.
image: https://cdn.prod.website-files.com/684c7feb2840dfb49721d35e/6862dec04f75134e66f20c0a_phospholutions_careers_header.jpg
layout: provider
modified: '2026-12-18'
name: Phospholutions
nav: Providers
network: true
overview: 'Phospholutions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Sustainability, Phosphorus, and Technology.


  Phospholutions'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.23
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Phospholutions Domain Security
  slug: phospholutions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: phospholutions
tags:
- Company
- Agriculture
- Sustainability
- Phosphorus
- Technology
website: https://www.phospholutions.com/
---
