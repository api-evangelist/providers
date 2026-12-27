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
- description: Makerverse provides a platform for makers; no public machine‑readable API contract was found.
  name: Makerverse API
  slug: makerverse-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/makerverse/vendors/makerverse-vendors.yml
  title: ''
  type: Vendors
  url: vendors/makerverse-vendors.yml
- group: agent
  href: https://artifacts.apis.io/makerverse/llms/makerverse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/makerverse-llms.txt
- group: other
  href: https://artifacts.apis.io/makerverse/hosts/makerverse-hosts.yml
  title: ''
  type: Hosts
  url: hosts/makerverse-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.makerverse.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.makerverse.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.makerverse.com/press/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.makerverse.com/
- group: auth
  href: https://artifacts.apis.io/makerverse/security/makerverse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makerverse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.makerverse.com
created: '2026-12-15'
description: MakerVerse operates a cloud‑based platform that connects customers with a vetted supply chain to source industrial parts. It provides on‑demand manufacturing across CNC machining, additive manufacturing, sheet metal fabrication, injection molding, rapid casting and other technologies, offering instant quoting, design‑for‑manufacturing tools and engineering support for industries such as aerospace, automotive and consumer goods.
image: https://www.makerverse.com/wp-content/uploads/2023/10/mv-header-illustration-min.png
layout: provider
modified: '2026-12-15'
name: Makerverse
nav: Providers
network: true
overview: 'Makerverse is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Manufacturing, CNC Machining, 3D Printing, Sheet Metal Fabrication, and Injection Molding.


  Makerverse''s developer surface includes documentation and 8 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 11.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.14
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Makerverse Domain Security
  slug: makerverse-domain-security
  summary_line: TLSv1.2 · DMARC
slug: makerverse
tags:
- Manufacturing
- CNC Machining
- 3D Printing
- Sheet Metal Fabrication
- Injection Molding
- Industrial Parts
- Supply Chain
- Engineering Services
website: https://www.makerverse.com
---
