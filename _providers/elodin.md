---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Versioned protobuf/gRPC API (package elodin.db.v1) for the self-hosted Elodin DB telemetry database, used to ingest, query (including SQL), and stream component and message data from any gRPC-supporte
  name: Elodin DB gRPC API
  slug: elodin-db-grpc-api
- description: Protobuf message contract (package elodin.broadcast) used by Elodin flight software's UDP component broadcast to share component telemetry between nodes; message definitions only, no gRPC service.
  name: Elodin UDP Component Broadcast
  slug: elodin-component-broadcast
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/elodin/cli/elodin-cli.yml
  title: ''
  type: CLI
  url: cli/elodin-cli.yml
- group: operate
  href: https://artifacts.apis.io/elodin/changelog/elodin-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/elodin-changelog.yml
- group: design
  href: https://artifacts.apis.io/elodin/conventions/elodin-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/elodin-conventions.yml
- group: design
  href: https://artifacts.apis.io/elodin/conventions/elodin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/elodin-conventions.yml
- group: auth
  href: https://artifacts.apis.io/elodin/authentication/elodin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/elodin-authentication.yml
- group: design
  href: https://artifacts.apis.io/elodin/lifecycle/elodin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/elodin-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/elodin/errors/elodin-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/elodin-error-codes.yml
- group: design
  href: https://artifacts.apis.io/elodin/conformance/elodin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elodin-conformance.yml
- group: agent
  href: https://artifacts.apis.io/elodin/llms/elodin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elodin-llms.txt
- group: agent
  href: https://artifacts.apis.io/elodin/well-known/elodin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elodin-well-known.yml
- group: other
  href: https://artifacts.apis.io/elodin/hosts/elodin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elodin-hosts.yml
- group: build
  href: https://artifacts.apis.io/elodin/integrations/elodin-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/elodin-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/elodin/vendors/elodin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elodin-vendors.yml
- group: build
  href: https://artifacts.apis.io/elodin/packages/elodin-packages.yml
  title: ''
  type: SDKs
  url: packages/elodin-packages.yml
- group: build
  href: https://artifacts.apis.io/elodin/packages/elodin-packages.yml
  title: ''
  type: Packages
  url: packages/elodin-packages.yml
- group: auth
  href: https://artifacts.apis.io/elodin/security/elodin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elodin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.elodin.systems/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.elodin.systems/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.elodin.systems/home/quickstart/
- group: company
  title: ''
  type: Blog
  url: https://www.elodin.systems/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/elodin-sys
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.elodin.systems/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.elodin.systems/privacy-policy
created: '2026-12-15'
description: Elodin (Elodin Systems, Inc.) builds a platform for building, testing and deploying autonomous systems, with a focus on rapid design, testing and simulation of drones, satellites and aerospace control systems. Its stack combines a physics simulation platform driven by a Python SDK and CLI, the Aleph flight computer, flight software for SITL and HITL testing, and the Elodin DB telemetry database with gRPC and Python clients. The core project is open source on GitHub; the company is backed by Y Combinator.
image: https://cdn.prod.website-files.com/65b83ac4cf86c236d2b91487/66849f138cac803568940e3a_Open%20Graph.png
layout: provider
modified: '2026-12-15'
name: Elodin
nav: Providers
network: true
overview: 'Elodin is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Simulation, Drones, and Satellite.


  Elodin''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, engineering blog, and 17 more developer resources.'
plans:
- name: Elodin Plans Pricing
  plan_count: 0
  slug: elodin-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Elodin Rate Limits
  slug: elodin-rate-limits
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    base: 33.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.05
  coverage:
    artifact_dirs: 20
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 19.3
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 58.1
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Elodin Authentication
  slug: elodin-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Elodin Domain Security
  slug: elodin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: elodin
tags:
- Company
- Aerospace
- Simulation
- Drones
- Satellite
- Autonomous Systems
- Flight Software
- Robotics
website: https://www.elodin.systems/
---
