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
- group: design
  href: https://artifacts.apis.io/nakedenergy/conformance/nakedenergy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nakedenergy-conformance.yml
- group: other
  href: https://artifacts.apis.io/nakedenergy/hosts/nakedenergy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nakedenergy-hosts.yml
- group: other
  href: https://artifacts.apis.io/nakedenergy/vendors/nakedenergy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nakedenergy-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.nakedenergy.com/media
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.nakedenergy.com/partner-with-us/developers
- group: company
  title: ''
  type: Blog
  url: https://www.nakedenergy.com/media/blog
- group: auth
  href: https://artifacts.apis.io/nakedenergy/security/nakedenergy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nakedenergy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nakedenergy.com
coverage:
  checked: '2026-12-16'
  detail: No OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contracts were found on the provider's website or documented hosts.
  evidence:
  - status: error
    url: https://www.nakedenergy.com/openapi.json
  - status: error
    url: https://www.nakedenergy.com/api/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: 'Nakedenergy is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://cdn.prod.website-files.com/68cbecda3de42caf96b98736/6985a18a4b17a0803801ae31_OG-graph%20image%20png.png
layout: provider
modified: '2026-12-16'
name: Nakedenergy
nav: Providers
network: true
overview: 'Nakedenergy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include solar thermal, solar PVT, Heat as a Service, Commercial, and Industrial.


  Nakedenergy''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 13.2
      score: 7.4
      weight: 0.15
    base: 8.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.74
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 41.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.7
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nakedenergy Domain Security
  slug: nakedenergy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nakedenergy
tags:
- solar thermal
- solar PVT
- Heat as a Service
- Commercial
- Industrial
- Renewable Energy
- System Design
- Operations & Maintenance
website: https://www.nakedenergy.com
---
