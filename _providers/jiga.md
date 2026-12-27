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
- description: Jiga provides a managed custom parts manufacturing platform with quoting, order tracking, and collaboration via a cloud portal.
  name: Jiga API
  slug: jiga-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/jiga/conformance/jiga-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jiga-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jiga/llms/jiga-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jiga-llms.txt
- group: agent
  href: https://artifacts.apis.io/jiga/well-known/jiga-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jiga-well-known.yml
- group: other
  href: https://artifacts.apis.io/jiga/hosts/jiga-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jiga-hosts.yml
- group: other
  href: https://artifacts.apis.io/jiga/vendors/jiga-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jiga-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jiga.io/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jiga.io/privacy/
- group: start
  title: ''
  type: Login
  url: http://app.jiga.io/login
- group: start
  title: ''
  type: GettingStarted
  url: https://help.jiga.io/getting-started/8dT4ZL2u22Np6v7JXo4PxL
- group: auth
  href: https://artifacts.apis.io/jiga/security/jiga-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jiga-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jiga.io
- group: docs
  title: ''
  type: Documentation
  url: https://help.jiga.io
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.jiga.io
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found on the provider's API host despite probing common spec endpoints.
  evidence:
  - status: 404
    url: https://api.jiga.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Jiga is a managed custom parts manufacturing platform that connects engineers and designers with a global network of vetted machine shops. It offers CNC machining, sheet‑metal fabrication, 3D printing, injection molding and aerospace‑grade production, handling quoting, order tracking and collaboration through a cloud‑based portal. The company emphasizes remote work, IP protection, and compliance with ITAR and export regulations, aiming to streamline supply‑chain logistics for complex parts.
image: https://jiga.io/wp-content/uploads/2026/07/Jiga-homepage-preview-5.png
layout: provider
modified: '2026-12-17'
name: Jiga
nav: Providers
network: true
overview: 'Jiga is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Manufacturing, Custom Parts, Supply Chain, Remote Work, and Engineering.


  Jiga''s developer surface includes getting-started guide, documentation, and 11 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    base: 17.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.88
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 17.9
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Jiga Domain Security
  slug: jiga-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jiga
tags:
- Manufacturing
- Custom Parts
- Supply Chain
- Remote Work
- Engineering
website: https://jiga.io
---
