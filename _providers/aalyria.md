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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.7
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The Northbound Interface allows humans or applications to define and orchestrate a Spacetime network. It carries the Model API (NMTS entities and relationships describing platforms, antennas, interfac
  name: Spacetime Northbound Interface (NBI)
  slug: spacetime-nbi
- description: The Southbound Interface, also called the Control to Data-plane Interface (CDPI), is the collection of gRPC services through which devices participating in a Spacetime network communicate with the con
  name: Spacetime Southbound Interface (SBI / CDPI)
  slug: spacetime-sbi
- description: The Federation API, or East-West Interface, allows peer networks to request and to supply network resources and interconnections between partners' networks. It carries the Interconnect service, throug
  name: Spacetime Federation API (East-West Interface)
  slug: spacetime-federation
- description: 'The Status API is a small operational gRPC service exposed by every Spacetime instance. GetVersion returns the semantic version of the running Spacetime build, and GetMetrics returns instance insight '
  name: Spacetime Status API
  slug: spacetime-status
artifact_total: 11
common:
- group: operate
  title: ''
  type: Releases
  url: https://github.com/aalyria/api/releases
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/aalyria/api/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.aalyria.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.spacetime.aalyria.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spacetime.aalyria.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.spacetime.aalyria.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.spacetime.aalyria.com/api/nbi/build-your-first-scenario/
- group: auth
  href: https://artifacts.apis.io/aalyria/authentication/aalyria-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aalyria-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aalyria
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/aalyria/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aalyria.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aalyria.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://github.com/aalyria/api/issues
- group: other
  href: https://artifacts.apis.io/aalyria/grpc/aalyria-grpc-index.yml
  title: ''
  type: Protobuf
  url: grpc/aalyria-grpc-index.yml
- group: build
  href: https://artifacts.apis.io/aalyria/packages/aalyria-packages.yml
  title: ''
  type: Packages
  url: packages/aalyria-packages.yml
- group: build
  href: https://artifacts.apis.io/aalyria/packages/aalyria-packages.yml
  title: ''
  type: SDKs
  url: packages/aalyria-packages.yml
- group: build
  href: https://artifacts.apis.io/aalyria/cli/aalyria-cli.yml
  title: ''
  type: CLI
  url: cli/aalyria-cli.yml
- group: operate
  href: https://artifacts.apis.io/aalyria/changelog/aalyria-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aalyria-changelog.yml
- group: design
  href: https://artifacts.apis.io/aalyria/lifecycle/aalyria-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aalyria-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.spacetime.aalyria.com/dev-guides/api-stability-levels/
- group: design
  href: https://artifacts.apis.io/aalyria/conventions/aalyria-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aalyria-conventions.yml
- group: design
  href: https://artifacts.apis.io/aalyria/conformance/aalyria-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aalyria-conformance.yml
- group: design
  href: https://artifacts.apis.io/aalyria/errors/aalyria-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aalyria-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aalyria/data-model/aalyria-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aalyria-data-model.yml
- group: agent
  href: https://artifacts.apis.io/aalyria/llms/aalyria-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aalyria-llms.txt
- group: agent
  href: https://artifacts.apis.io/aalyria/mcp/aalyria-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/aalyria-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aalyria/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/aalyria/security/aalyria-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aalyria-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/aalyria/terms/aalyria-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aalyria-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aalyria/privacy/aalyria-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aalyria-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/aalyria/deprecation/aalyria-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/aalyria-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/aalyria/eligibility/aalyria-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aalyria-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aalyria/data-license/aalyria-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aalyria-data-license.yml
created: '2026-08-02'
description: 'Aalyria Technologies builds software and hardware for operating resilient, high-throughput networks in motion across space, air, land and sea. Its flagship platform, Spacetime, is a temporospatial software-defined networking (SDN) system that models the time-dynamic position and orientation of satellites, aircraft, ships and ground stations, then continuously plans, schedules and steers the links between them. Spacetime is programmable through three open, Apache-2.0 licensed gRPC/Protocol Buffers APIs published at github.com/aalyria/api: a Northbound Interface (NBI) for defining and orchestrating the network model and provisioning traffic-engineering policies, a Southbound Interface (SBI, also called CDPI) through which participating devices receive schedule updates and push telemetry, and a Federation (East-West) API through which peer network operators request and supply interconnections and capacity. Aalyria also produces Tightbeam, a free-space optical communications system.
  The company was spun out of Alphabet in 2022, carrying technology developed for Project Loon and Taara.'
image: https://kinlane-productions2.s3.amazonaws.com/api-evangelist-site/companies/aalyria.png
layout: provider
modified: '2026-08-02'
name: Aalyria
nav: Providers
network: true
overview: 'Aalyria is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Networking, Satellite, Space, and Telecommunications.


  Aalyria''s developer surface includes documentation, API reference, getting-started guide, authentication, support, CLI, changelog, and 26 more developer resources.'
random_paper: 19
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 20.4
      score: 17.9
      weight: 0.15
    - against: base
      contribution: -1.48
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 39.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.98
  coverage:
    artifact_dirs: 23
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 4.5
    contract_quality: 28.6
    developer_ergonomics: 71.5
    discoverability: 78.6
    operational_transparency: 31.0
  open_source:
    applies: true
    score: 25.0
  previous_composite: 38.0
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aalyria/aalyria-2026-08-07T160729.png
security:
- kind: authentication
  name: Aalyria Authentication
  slug: aalyria-authentication
  summary_line: jwt-bearer/openIdConnect · 3 schemes
- kind: domain-security
  name: Aalyria Domain Security
  slug: aalyria-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: Build and maintain the Spacetime network model
  slug: aalyria-build-network-model
  url: https://artifacts.apis.io/aalyria/skills/aalyria-build-network-model.md
- name: Connect to a Spacetime instance and verify credentials
  slug: aalyria-connect-and-verify-instance
  url: https://artifacts.apis.io/aalyria/skills/aalyria-connect-and-verify-instance.md
- name: Federate capacity with a peer network operator
  slug: aalyria-federate-with-peer-network
  url: https://artifacts.apis.io/aalyria/skills/aalyria-federate-with-peer-network.md
- name: Operate a Spacetime SBI agent (control stream and telemetry)
  slug: aalyria-operate-sbi-agent
  url: https://artifacts.apis.io/aalyria/skills/aalyria-operate-sbi-agent.md
- name: Provision traffic-engineering intent and inspect the computed solution
  slug: aalyria-provision-and-inspect-routes
  url: https://artifacts.apis.io/aalyria/skills/aalyria-provision-and-inspect-routes.md
slug: aalyria
tags:
- Company
- Networking
- Satellite
- Space
- Telecommunications
- Software Defined Networking
- Orchestration
- Aerospace
- Defense
- Connectivity
- gRPC
- Protocol Buffers
- Telemetry
- Optical Communications
website: https://www.aalyria.com/
---
