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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: EVPassport provides an API for managing charging stations and usage data, as described in their developer portal.
  name: EVPassport API
  slug: evpassport-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/evpassport/vendors/evpassport-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evpassport-vendors.yml
- group: agent
  href: https://artifacts.apis.io/evpassport/llms/evpassport-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evpassport-llms.txt
- group: agent
  href: https://artifacts.apis.io/evpassport/well-known/evpassport-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evpassport-well-known.yml
- group: other
  href: https://artifacts.apis.io/evpassport/hosts/evpassport-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evpassport-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://help.evpassport.com/s/
- group: docs
  title: ''
  type: Documentation
  url: https://help.evpassport.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EVPassport
- group: auth
  href: https://artifacts.apis.io/evpassport/security/evpassport-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evpassport-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evpassport.com/
coverage:
  checked: '2026-12-01'
  detail: Documentation is public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL spec was found.
  evidence:
  - status: 200
    url: https://docs.partner-api.evpassport.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: EVPassport provides enterprise‑grade electric vehicle charging solutions for large‑scale deployments across multi‑family, hospitality, parking, and workplace sectors in North America. Backed by long‑term institutional capital and over 20 years of infrastructure expertise, EVPassport delivers reliable, high‑quality, best‑value charging networks, handling design, installation, operation, and support for corporate clients.
image: https://evpassport.com/wp-content/uploads/2025/08/ev-og.jpg
layout: provider
modified: '2026-12-01'
name: EVPassport – Enterprise EV Charging Solutions
nav: Providers
network: true
overview: 'EVPassport – Enterprise EV Charging Solutions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include EV Charging, Enterprise, Infrastructure, North America, and Software-as-a-Service.


  EVPassport – Enterprise EV Charging Solutions'' developer surface includes support, documentation, and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 13.2
      score: 6.6
      weight: 0.15
    base: 9.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.86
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
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EVPassport – Enterprise EV Charging Solutions Domain Security
  slug: evpassport-domain-security
  summary_line: TLSv1.3 · DMARC
slug: evpassport
tags:
- EV Charging
- Enterprise
- Infrastructure
- North America
- Software-as-a-Service
website: https://evpassport.com/
---
