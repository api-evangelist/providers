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
    mcp_server: documented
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://nexus0ne.substack.com/feed
- group: company
  title: ''
  type: Website
  url: https://www.nx1.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://github.com/nexuscognitive
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nexuscognitive
- group: company
  title: ''
  type: Blog
  url: https://www.nx1.io/blog
- group: agent
  href: https://artifacts.apis.io/nexus-one/llms/nexus-one-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexus-one-llms.txt
- group: build
  href: https://artifacts.apis.io/nexus-one/packages/nexus-one-packages.yml
  title: ''
  type: Packages
  url: packages/nexus-one-packages.yml
- group: build
  href: https://artifacts.apis.io/nexus-one/packages/nexus-one-packages.yml
  title: ''
  type: SDKs
  url: packages/nexus-one-packages.yml
- group: agent
  href: https://artifacts.apis.io/nexus-one/mcp/nexus-one-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nexus-one-mcp.yml
- group: auth
  href: https://artifacts.apis.io/nexus-one/well-known/nexus-one-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nexus-one-security.txt
- group: agent
  href: https://artifacts.apis.io/nexus-one/well-known/nexus-one-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nexus-one-well-known.yml
- group: auth
  href: https://artifacts.apis.io/nexus-one/security/nexus-one-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/nexus-one-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nexus-one/security/nexus-one-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nexus-one-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nexus-one/security/nexus-one-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexus-one-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nexus-one/security/nexus-one-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nexus-one-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nexus-one/security/nexus-one-trust-center.yml
  title: ''
  type: Compliance
  url: security/nexus-one-trust-center.yml
- group: design
  href: https://artifacts.apis.io/nexus-one/conformance/nexus-one-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nexus-one-conformance.yml
created: '2026-07-17'
description: NexusOne, by Nexus Cognitive, is a composable open data architecture that lays horizontally across an entire enterprise data estate — connecting on-prem, cloud, hybrid, and legacy systems through one universal identity, governance, and operational control plane. Built on 85+ deeply integrated open-source tools (Iceberg, Trino, Spark, Ranger, Keycloak, DataHub, Gravitino, Airflow, and more), it positions itself as "The Data Layer for AI," making every system operate as a single coherent, agent-callable system without data migration or vendor lock-in. Founded in 2022, headquartered in Atlanta, GA, and backed by Insight Partners.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nexus-one.png
layout: provider
mcp_servers:
- description: NexusOne describes MCP (Model Context Protocol) endpoint exposure as part of its "Composable Intelligence" layer, so AI agents can discover and act on governed data products across the estate. The MCP
  name: NexusOne MCP
  slug: nexusone-mcp
modified: '2026-10-06'
name: Nexus One
nav: Providers
network: true
overview: 'Nexus One is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Infrastructure, Data Governance, Artificial Intelligence, and Data Platform.


  Nexus One''s developer surface includes engineering blog and 16 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 15.1
      score: 22.1
      weight: 0.15
    base: 15.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.87
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nexus-one/nexus-one-2026-08-07T185225.png
security:
- kind: domain-security
  name: Nexus One Domain Security
  slug: nexus-one-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nexus One Vulnerability Disclosure
  slug: nexus-one-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Nexus One Trust Center
  slug: nexus-one-trust-center
  summary_line: SOC 2, ISO 27001, HITRUST
slug: nexus-one
tags:
- Company
- Data Infrastructure
- Data Governance
- Artificial Intelligence
- Data Platform
- Control Plane
- Open Source
- Data
- Platform
- Integration
website: https://www.nx1.io/
---
