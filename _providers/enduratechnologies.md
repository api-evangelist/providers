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
- group: other
  href: https://artifacts.apis.io/enduratechnologies/hosts/enduratechnologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enduratechnologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/enduratechnologies/vendors/enduratechnologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enduratechnologies-vendors.yml
- group: auth
  href: https://artifacts.apis.io/enduratechnologies/security/enduratechnologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enduratechnologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.enduratechnologies.com
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://www.enduratechnologies.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.enduratechnologies.com/privacy
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 200
    url: https://www.enduratechnologies.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Endura Technologies, founded in 2014, delivers next‑generation digital power‑delivery architectures for high‑performance AI compute platforms. Leveraging over 60 patents, the company provides ultra‑high current density, low voltage droop, and rapid transient response for multi‑kilowatt AI accelerators. Endura’s solutions span custom silicon, 2.5D/3D integration, and advanced power management, serving demanding data‑center and edge workloads. Backed by Bridgewest Group, Endura partners with leading semiconductor and system designers to accelerate AI hardware innovation worldwide.
image: http://static1.squarespace.com/static/68bfa4cba7aa160042b1aef3/t/690a61573eb8bc03a9680bda/1762287959810/Endura_SocialSharingImage.png?format=1500w
layout: provider
modified: '2026-12-01'
name: Enduratechnologies
nav: Providers
network: true
overview: Enduratechnologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Power Delivery, AI Compute, High‑Performance Compute, 2.5D Integration, and 3D Integration.
random_paper: 3
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.46
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Enduratechnologies Domain Security
  slug: enduratechnologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: enduratechnologies
tags:
- Power Delivery
- AI Compute
- High‑Performance Compute
- 2.5D Integration
- 3D Integration
- Custom Silicon
website: https://www.enduratechnologies.com
---
