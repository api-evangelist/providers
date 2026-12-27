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
- description: API reference and playground for Sandai's white‑label avatar platform.
  name: Sandai API
  slug: sandai-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/sandai/hosts/sandai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sandai-hosts.yml
- group: other
  href: https://artifacts.apis.io/sandai/vendors/sandai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sandai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sandai/security/sandai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sandai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sandai.org/
- group: docs
  title: ''
  type: Documentation
  url: https://sandai.org/api_playground
- group: other
  title: ''
  type: Imprint
  url: https://sandai.org/imprint
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sandai.org/privacy_policy
coverage:
  checked: '2026-12-21'
  detail: The provider's docs page https://sandai.org/api_playground contains only a JavaScript playground without a downloadable OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://sandai.org/api_playground
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Sandai provides white‑label 3D avatar solutions for agencies and studios, enabling them to sell custom talking avatars as a service. Their platform lets clients integrate AI‑driven avatars into websites, exhibitions, or apps, with flexible pricing, hosting, and ongoing support. Sandai handles avatar creation, customization, and deployment, offering a turnkey solution for interactive 3D experiences.
layout: provider
modified: '2026-12-21'
name: Sandai
nav: Providers
network: true
overview: 'Sandai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, White Label, 3D Avatars, Artificial Intelligence, and Interactive.


  Sandai''s developer surface includes documentation and 6 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 8.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.33
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sandai Domain Security
  slug: sandai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sandai
tags:
- Company
- White Label
- 3D Avatars
- Artificial Intelligence
- Interactive
website: https://sandai.org/
---
