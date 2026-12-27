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
- description: 'Partner SDK for integrating applications, data services and hardware into the UFORCE C2 command-and-control ecosystem: RESTful and WebSocket APIs for platform telemetry, tasking and sensor data, MAVLi'
  name: UFORCE C2 SDK
  slug: uforce-c2-sdk
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/uforce/conformance/uforce-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uforce-conformance.yml
- group: other
  href: https://artifacts.apis.io/uforce/hosts/uforce-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/uforce-hosts.yml
- group: build
  href: https://artifacts.apis.io/uforce/integrations/uforce-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/uforce-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/uforce/vendors/uforce-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/uforce-vendors.yml
- group: auth
  href: https://artifacts.apis.io/uforce/security/uforce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uforce-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.uforce.com/
- group: company
  title: ''
  type: About
  url: https://www.uforce.com/company
- group: company
  title: ''
  type: Newsroom
  url: https://www.uforce.com/newsroom
- group: company
  title: ''
  type: Careers
  url: https://www.uforce.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uforce.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uforce.com/terms-of-use
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uforce-global/
coverage:
  checked: '2026-12-24'
  detail: The UFORCE C2 page describes a C2 SDK with RESTful and WebSocket APIs offered through its C2 Partner Program, but publishes no reference, base URL or contract and directs integrators to "contact UFORCE directly" at inquiries@uforce.com.
  evidence:
  - status: 200
    url: https://www.uforce.com/c2
  - status: 404
    url: https://uforce.com/llms.txt
  - status: 404
    url: https://www.uforce.com/.well-known/security.txt
  reason: sales-gate
  state: gated
created: '2026-12-24'
description: UFORCE (UFORCE GLOBAL LTD, registered in England and Wales) is a defense technology company founded by Ukrainian technologists that builds combat-proven unmanned systems for air, land and sea, plus remote weapon stations, interceptors and the UFORCE C2 multi-domain command-and-control and autonomy platform. UFORCE C2 is described as vendor-agnostic and NATO-compatible, and its C2 SDK offers RESTful and WebSocket APIs for platform telemetry, tasking and sensor data, MAVLink compatibility, STANAG 4817 support and Cursor on Target output for ATAK; the SDK is available to integration partners on request, with no public documentation.
image: https://cdn.prod.website-files.com/69844f2062f5867ca9e6b409/6a2686c7acc91890e358a5b9_Open%20Graph%20image.png
layout: provider
modified: '2026-12-24'
name: UFORCE
nav: Providers
network: true
overview: UFORCE is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defense, Unmanned Systems, Drones, and Command and Control.
random_paper: 4
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 11.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.2
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.9
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UFORCE Domain Security
  slug: uforce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: uforce
tags:
- Company
- Defense
- Unmanned Systems
- Drones
- Command and Control
- Autonomy
- Robotics
website: https://www.uforce.com/
---
