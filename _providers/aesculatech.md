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
- description: Public API documentation not found; no machine‑readable contracts were discovered.
  name: AesculaTech API
  slug: aesculatech-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/aesculatech/hosts/aesculatech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aesculatech-hosts.yml
- group: auth
  href: https://artifacts.apis.io/aesculatech/security/aesculatech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aesculatech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aesculatech.com/
created: '2026-12-06'
description: AesculaTech uses a new class of smart materials to develop biomedical and consumer products that are engineered to be adaptable and responsive. Their technology focuses on creating materials that can change properties in response to environmental stimuli, enabling innovative applications in healthcare devices, wearables, and everyday consumer goods. By leveraging advanced material science, AesculaTech aims to deliver customizable solutions that improve user experience and functionality across multiple industries.
image: https://aesculatech.com/wp-content/uploads/2020/09/uscf-01-e1602698618274.png
layout: provider
modified: '2026-12-06'
name: AesculaTech
nav: Providers
network: true
overview: AesculaTech is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Materials, Biomedical, Consumer Products, and Adaptive Technology.
random_paper: 34
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.61
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 3.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aesculatech/aesculatech-2026-12-08T091348.png
security:
- kind: domain-security
  name: AesculaTech Domain Security
  slug: aesculatech-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aesculatech
tags:
- Company
- Smart Materials
- Biomedical
- Consumer Products
- Adaptive Technology
website: https://www.aesculatech.com/
---
