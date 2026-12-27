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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/bti-systems-juniper/security/bti-systems-juniper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bti-systems-juniper-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.juniper.net/
- group: docs
  title: BTI Series Technical Documentation
  type: Documentation
  url: https://www.juniper.net/documentation/en_US/release-independent/bti/information-products/pathway-pages/bti-series/index.html
- group: docs
  title: proNX Optical Director Documentation (northbound REST APIs)
  type: APIReference
  url: https://www.juniper.net/documentation/product/us/en/pronx-optical-director/
- group: operate
  title: Juniper Support Portal
  type: Support
  url: https://supportportal.juniper.net/
- group: design
  href: https://artifacts.apis.io/bti-systems-juniper/lifecycle/bti-systems-juniper-lifecycle.yml
  title: Company and Product Lifecycle
  type: Lifecycle
  url: lifecycle/bti-systems-juniper-lifecycle.yml
- group: operate
  title: BTI Series End of Life Dates and Milestones
  type: Deprecation
  url: https://support.juniper.net/support/eol/product/bti_series/
- group: auth
  href: https://artifacts.apis.io/bti-systems-juniper/security/bti-systems-juniper-domain-security.yml
  title: Domain Security Probe
  type: DomainSecurity
  url: security/bti-systems-juniper-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bti-systems-juniper/well-known/bti-systems-juniper-well-known.yml
  title: Well-Known Discovery Probe
  type: WellKnown
  url: well-known/bti-systems-juniper-well-known.yml
- group: agent
  href: https://artifacts.apis.io/bti-systems-juniper/llms/bti-systems-juniper-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/bti-systems-juniper-llms.txt
created: '2026-07-17'
description: BTI Systems was an Ottawa, Ontario based supplier of cloud and metro packet-optical networking systems and software, best known for the BTI 7800 Series Packet Optical Transport platform, the BTI 800 Series, and the proNX family of management software (proNX Service Manager and proNX Optical Director). Juniper Networks acquired the remaining ownership interest in BTI Systems for approximately $25.8 million in cash, closing the acquisition on April 1, 2016, to accelerate open and automated packet-optical transport and SDN/NFV capabilities. BTI no longer operates as an independent company and publishes no independent developer portal or public API; the BTI Series and proNX product lines are documented and supported under Juniper Networks, whose proNX Optical Director exposes REST APIs northbound for OSS/BSS integration with NETCONF and telemetry southbound. This profile is retained as an acquired-company record in the API Evangelist network, with the live vendor surface tracked
  in the juniper-networks profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bti-systems-juniper.png
layout: provider
modified: '2026-07-20'
name: BTI Systems (Juniper)
nav: Providers
network: true
overview: 'BTI Systems (Juniper) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Networking, Optical Networking, Packet Optical Transport, and Telecommunications.


  BTI Systems (Juniper)''s developer surface includes documentation, API reference, support, and 7 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 20.4
      score: 2.9
      weight: 0.15
    base: 10.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.02
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 7.1
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 2.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bti-systems-juniper/bti-systems-juniper-2026-07-25T204022.png
security:
- kind: domain-security
  name: BTI Systems (Juniper) Domain Security
  slug: bti-systems-juniper-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bti-systems-juniper
tags:
- Company
- Networking
- Optical Networking
- Packet Optical Transport
- Telecommunications
- Network Management
- SDN
- NFV
- Acquired
website: https://www.juniper.net/
---
