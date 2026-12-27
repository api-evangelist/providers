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
api_count: 1
apis:
- description: Energy in Cloud API documented via Databoom Swagger UI.
  name: EnergyInCloud API
  slug: energyincloud-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/energyincloud-com/hosts/energyincloud-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/energyincloud-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/energyincloud-com/vendors/energyincloud-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/energyincloud-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/energyincloud-com/security/energyincloud-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/energyincloud-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://energyincloud.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.databoom.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.databoom.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.energyincloud.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.energyincloud.com/#sez-contatti
- group: other
  href: https://artifacts.apis.io/energyincloud-com/privacy/energyincloud-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/energyincloud-com-privacy-policy.yml
coverage:
  checked: '2026-11-07'
  detail: No machine‑readable OpenAPI/GraphQL/AsyncAPI spec belonging to Energy in Cloud was found; the only Swagger spec discovered belongs to Databoom.
  evidence:
  - status: 200
    url: https://docs.databoom.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: Energy in Cloud offers the DATABOOM IoT platform, a cloud solution that enables industrial hardware to connect without new installations. It supports a wide range of current and future devices, providing a flexible, innovative solution. The platform is intuitive and easy to use, optimizing user experience and increasing work efficiency. DATABOOM facilitates complex data analysis across domains such as methodology, financial markets, and traffic, supporting informed decisions with precise, up‑to‑date data.
image: https://www.energyincloud.com/images/2024/02/energy.png
layout: provider
modified: '2026-11-06'
name: Energy in Cloud
nav: Providers
network: true
overview: 'Energy in Cloud is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include IoT, Cloud, Industrial, Data Analytics, and Platform.


  Energy in Cloud''s developer surface includes documentation, API reference, support, and 6 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 12.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.35
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Energy in Cloud Domain Security
  slug: energyincloud-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: energyincloud-com
tags:
- IoT
- Cloud
- Industrial
- Data Analytics
- Platform
website: https://energyincloud.com/
---
