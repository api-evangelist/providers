---
access_model:
  confidence: high
  gated: none
  gated_source: []
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - https://infranode.dev/en/
  - plans
  - authentication
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: InfraNode Agentic Access
  operation_count: 122
  slug: infranode-dev-agentic-access
  summary_line: 122 operations
api_count: 1
apis:
- baseURL: https://infranode.dev
  baseurl_source: declared
  conformant_ops: 79
  description: City register and normalised data for each German city, including weather, air quality, energy, charging, transit stops, demographics and public services.
  name: InfraNode Cities API
  slug: infranode-dev-cities-api
- baseURL: https://infranode.dev
  baseurl_source: declared
  conformant_ops: 1
  description: Compares one resource, such as weather, air quality or unemployment, across several German cities in a single call.
  name: InfraNode Compare API
  slug: infranode-dev-compare-api
- baseURL: https://infranode.dev
  baseurl_source: declared
  conformant_ops: 23
  description: 'Near real-time city data with its data timestamp and refresh interval: transit departures, trips and route status, traffic flow, roadworks, incidents, parking, charging occupancy, air and water levels'
  name: InfraNode Live API
  slug: infranode-dev-live-api
- baseURL: https://infranode.dev
  baseurl_source: declared
  conformant_ops: 2
  description: Service health, the status and licence of every upstream source, and the OpenAPI document itself.
  name: InfraNode Meta API
  slug: infranode-dev-meta-api
- baseURL: https://infranode.dev
  baseurl_source: declared
  description: Live departure and arrival boards for any German railway station by EVA number, covering all train categories with delays and disruption notices.
  name: InfraNode Stations API
  slug: infranode-dev-stations-api
artifact_total: 22
common:
- group: operate
  href: https://artifacts.apis.io/infranode-dev/rate-limits/infranode-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/infranode-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/infranode-dev/plans/infranode-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/infranode-dev-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/infranode-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/infranode-dev/conventions/infranode-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/infranode-dev-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/street1983nk/infranode/security/policy
- group: auth
  href: https://artifacts.apis.io/infranode-dev/security/infranode-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/infranode-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/infranode-dev/authentication/infranode-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infranode-dev-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://infranode.dev/en/roadmap/
- group: design
  href: https://artifacts.apis.io/infranode-dev/lifecycle/infranode-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/infranode-dev-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/infranode-dev/overlays/infranode-dev-cities-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infranode-dev-cities-overlay.yaml
- group: build
  href: https://artifacts.apis.io/infranode-dev/mcp/infranode-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/infranode-dev-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/infranode-dev/integrations/infranode-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/infranode-dev-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/infranode-dev/packages/infranode-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/infranode-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/infranode-dev/packages/infranode-dev-packages.yml
  title: ''
  type: Packages
  url: packages/infranode-dev-packages.yml
- group: other
  href: https://artifacts.apis.io/infranode-dev/capabilities/infranode-dev-capability-edges.yml
  title: infranode-dev Business Capability Map
  type: X-CapabilityMap
  url: capabilities/infranode-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/infranode-dev/agentic-access/infranode-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/infranode-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/infranode-dev/rules/infranode-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/infranode-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/infranode-dev/json-ld/infranode-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/infranode-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/infranode-dev/vocabulary/infranode-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/infranode-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/infranode-dev/data-model/infranode-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/infranode-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/infranode-dev/changelog/infranode-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/infranode-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/infranode-dev/errors/infranode-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/infranode-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/infranode-dev/conformance/infranode-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infranode-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/infranode-dev/llms/infranode-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infranode-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/infranode-dev/mcp/infranode-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/infranode-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/infranode-dev/hosts/infranode-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/infranode-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/infranode-dev/vendors/infranode-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/infranode-dev-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.infranode.dev/status/infranode
- group: operate
  title: ''
  type: Roadmap
  url: https://infranode.dev/en/roadmap/
- group: operate
  title: ''
  type: ChangeLog
  url: https://infranode.dev/en/changelog/
- group: auth
  href: https://artifacts.apis.io/infranode-dev/security/infranode-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infranode-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://infranode.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://infranode.dev/en/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://infranode.dev/en/quickstart/
- group: docs
  title: InfraNode documentation
  type: Documentation
  url: https://infranode.dev/en/quickstart/
- group: docs
  title: MCP server documentation
  type: Documentation
  url: https://infranode.dev/en/mcp/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://infranode.dev/en/
- group: learn
  title: ''
  type: Tutorials
  url: https://infranode.dev/en/tutorials/
- group: commercial
  title: Free, no key required
  type: Pricing
  url: https://infranode.dev/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://infranode.dev/en/privacy/
- group: commercial
  title: Imprint
  type: LegalNotice
  url: https://infranode.dev/en/imprint/
- group: build
  title: Source code (Apache-2.0)
  type: SourceCode
  url: https://github.com/street1983nk/infranode
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/street1983nk/infranode/blob/main/LICENSE
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/street1983nk
- group: operate
  title: GitHub issues
  type: Support
  url: https://github.com/street1983nk/infranode/issues
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/alster83-7133231/infranode/collection/pft781f/infranode-api
- group: other
  title: ''
  type: DataResidency
  url: https://infranode.dev/en/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://infranode.dev/en/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://infranode.dev/en/privacy/
created: '2026-10-31'
description: InfraNode is a free, keyless open-data REST API for large German cities. It brings weather, air quality, public transit, traffic, EV charging, energy and social statistics from official sources behind one JSON envelope that names the licence, origin and source status of each record. A hosted MCP server gives AI agents the same read-only data. No signup is needed, use is limited per IP address, and the source code is published under Apache-2.0.
image: https://infranode.dev/og-cover.png
json_schemas:
- name: CanonicalRecord
  property_count: 14
  slug: infranode-dev-canonical-record
- name: Health
  property_count: 4
  slug: infranode-dev-health
- name: Meta
  property_count: 5
  slug: infranode-dev-meta
- name: SourceStatus
  property_count: 3
  slug: infranode-dev-source-status
jsonld:
- class_count: 66
  name: Infranode Dev Context
  property_count: 272
  slug: infranode-dev-context
layout: provider
mcp_servers:
- description: InfraNode operates a hosted, keyless, read-only MCP server over Streamable HTTP. Tool names, descriptions, input schemas and annotations below were returned by an unauthenticated initialize and tools/
  name: InfraNode MCP Server
  slug: infranode
modified: '2026-12-24'
name: InfraNode
nav: Providers
network: true
overview: 'InfraNode publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Cities API, Compare API, Live API, and 2 more. Tagged areas include Company, Open Data, Germany, Cities, and Public APIs.


  The InfraNode catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  InfraNode''s developer surface includes authentication, changelog, API reference, getting-started guide, documentation, pricing, support, and 42 more developer resources.'
plans:
- name: InfraNode Plans Pricing
  plan_count: 1
  slug: infranode-dev-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 3
  name: InfraNode Rate Limits
  slug: infranode-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: InfraNode API Rules
  rule_count: 53
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 11
  slug: infranode-dev-rules
score:
  band: strong
  composite: 61.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.91
      facet: regulatory
      mean: 13.3
      score: 39.4
      weight: 0.15
    base: 57.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.71
  coverage:
    artifact_dirs: 30
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 24.9
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 66.6
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 83.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 39.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/infranode-dev/infranode-dev-2026-11-03T133805.png
security:
- kind: authentication
  name: InfraNode Authentication
  slug: infranode-dev-authentication
  summary_line: none · 1 scheme
- kind: domain-security
  name: InfraNode Domain Security
  slug: infranode-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: InfraNode Vulnerability Disclosure
  slug: infranode-dev-vulnerability-disclosure
  summary_line: contact published
skill_count: 4
skills:
- name: check-ev-charging
  slug: infranode-dev-check-ev-charging
  url: https://artifacts.apis.io/infranode-dev/skills/infranode-dev-check-ev-charging.md
- name: check-station-departures
  slug: infranode-dev-check-station-departures
  url: https://artifacts.apis.io/infranode-dev/skills/infranode-dev-check-station-departures.md
- name: compare-german-cities
  slug: infranode-dev-compare-german-cities
  url: https://artifacts.apis.io/infranode-dev/skills/infranode-dev-compare-german-cities.md
- name: explore-city-open-data
  slug: infranode-dev-explore-city-open-data
  url: https://artifacts.apis.io/infranode-dev/skills/infranode-dev-explore-city-open-data.md
slug: infranode-dev
tags:
- Company
- Open Data
- Germany
- Cities
- Public APIs
- MCP
- Weather
- Transit
website: https://infranode.dev/
---
