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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/entvantagedx/llms/entvantagedx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/entvantagedx-llms.txt
- group: agent
  href: https://artifacts.apis.io/entvantagedx/well-known/entvantagedx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/entvantagedx-well-known.yml
- group: other
  href: https://artifacts.apis.io/entvantagedx/hosts/entvantagedx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entvantagedx-hosts.yml
- group: other
  href: https://artifacts.apis.io/entvantagedx/vendors/entvantagedx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/entvantagedx-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.entvantagedx.com/news
- group: auth
  href: https://artifacts.apis.io/entvantagedx/security/entvantagedx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entvantagedx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.entvantagedx.com
created: '2026-12-01'
description: Entvantagedx provides technology solutions aimed at enhancing digital experiences for enterprises. The company focuses on integrating advanced analytics, user engagement tools, and data-driven insights to help businesses optimize their digital platforms. While detailed product information is limited, Entvantagedx positions itself as a partner for organizations seeking to improve customer interaction and operational efficiency through innovative software services.
layout: provider
modified: '2026-12-01'
name: Entvantagedx
nav: Providers
network: true
overview: Entvantagedx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Diagnostics, In Vitro, Healthcare, and Medical Devices.
random_paper: 9
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.68
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Entvantagedx Domain Security
  slug: entvantagedx-domain-security
  summary_line: TLSv1.3 · HSTS
slug: entvantagedx
tags:
- Company
- Diagnostics
- In Vitro
- Healthcare
- Medical Devices
website: https://www.entvantagedx.com
---
