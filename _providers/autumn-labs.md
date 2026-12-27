---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 29.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Autumn Labs Agentic Access
  operation_count: 4
  slug: autumn-labs-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://api.autumnlabs.io
  baseurl_source: declared
  description: The Metrics API from Autumn Labs, for metrics.
  name: Autumn Labs Metrics API
  slug: autumn-labs-metrics-api
- baseURL: https://api.autumnlabs.io
  baseurl_source: declared
  description: The Sites API from Autumn Labs, for sites.
  name: Autumn Labs Sites API
  slug: autumn-labs-sites-api
- baseURL: https://api.autumnlabs.io
  baseurl_source: declared
  description: The Station API from Autumn Labs, for station.
  name: Autumn Labs Station API
  slug: autumn-labs-station-api
- baseURL: https://api.autumnlabs.io
  baseurl_source: declared
  description: The units API from Autumn Labs, for units.
  name: Autumn Labs Units API
  slug: autumn-labs-units-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/autumn-labs/capabilities/autumn-labs-capability-edges.yml
  title: Autumn Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/autumn-labs-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/autumn-labs/agentic-access/autumn-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/autumn-labs-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/autumn-labs/rules/autumn-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/autumn-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/autumn-labs/json-ld/autumn-labs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/autumn-labs-context.jsonld
- group: design
  href: https://artifacts.apis.io/autumn-labs/vocabulary/autumn-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/autumn-labs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/autumn-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/autumn-labs/data-model/autumn-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/autumn-labs-data-model.yml
- group: build
  href: https://artifacts.apis.io/autumn-labs/cli/autumn-labs-cli.yml
  title: ''
  type: CLI
  url: cli/autumn-labs-cli.yml
- group: design
  href: https://artifacts.apis.io/autumn-labs/conventions/autumn-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/autumn-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/autumn-labs/lifecycle/autumn-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/autumn-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/autumn-labs/errors/autumn-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/autumn-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/autumn-labs/conformance/autumn-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autumn-labs-conformance.yml
- group: other
  href: https://artifacts.apis.io/autumn-labs/overlays/autumn-labs-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/autumn-labs-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/autumn-labs/hosts/autumn-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autumn-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/autumn-labs/integrations/autumn-labs-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/autumn-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/autumn-labs/vendors/autumn-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autumn-labs-vendors.yml
- group: build
  href: https://artifacts.apis.io/autumn-labs/packages/autumn-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/autumn-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/autumn-labs/packages/autumn-labs-packages.yml
  title: ''
  type: Packages
  url: packages/autumn-labs-packages.yml
- group: auth
  href: https://artifacts.apis.io/autumn-labs/authentication/autumn-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autumn-labs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/autumn-labs/security/autumn-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autumn-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.autumnlabs.io/
- group: docs
  title: ''
  type: Documentation
  url: https://autumnlabs.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://autumnlabs.io/docs/introduction/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://autumnlabs.io/docs/reference/api/getMetrics
- group: company
  title: ''
  type: Blog
  url: https://autumnlabs.io/blog
- group: operate
  title: ''
  type: Support
  url: https://help.autumnlabs.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://feedback.autumnlabs.io/changelog
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback.autumnlabs.io/roadmap
created: '2026-12-09'
description: Autumn Labs is a Y Combinator-backed manufacturing intelligence platform that monitors and controls test and assembly stations, robots and machines on factory lines. A client service and Python SDK running on each station's industrial PC stream station states, unit tracking and metrics to Autumn Labs' cloud, and a read-only REST Data API returns metrics, units, station summaries and sites to enterprise customers holding a dashboard-issued JWT.
image: https://www.autumnlabs.io/favicon.ico
json_schemas:
- name: MetricsResponse
  property_count: 3
  slug: autumn-labs-metrics-response
- name: SitesResponse
  property_count: 3
  slug: autumn-labs-sites-response
- name: StationSummaryResponse
  property_count: 3
  slug: autumn-labs-station-summary-response
- name: UnitsResponse
  property_count: 3
  slug: autumn-labs-units-response
jsonld:
- class_count: 7
  name: Autumn Labs Context
  property_count: 30
  slug: autumn-labs-context
layout: provider
modified: '2026-12-09'
name: Autumn Labs
nav: Providers
network: true
overview: 'Autumn Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Metrics API, Sites API, Station API, and 1 more. Tagged areas include Company, Manufacturing, Industrial IoT, Factory Analytics, and Statistical Process Control.


  The Autumn Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Autumn Labs'' developer surface includes CLI, authentication, documentation, getting-started guide, API reference, engineering blog, support, and 21 more developer resources.'
plans:
- name: Autumn Labs Plans Pricing
  plan_count: 0
  slug: autumn-labs-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Autumn Labs Rate Limits
  slug: autumn-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Autumn Labs API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: autumn-labs-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 43.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.85
  coverage:
    artifact_dirs: 30
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 74.4
    developer_ergonomics: 64.5
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 42.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Autumn Labs Authentication
  slug: autumn-labs-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Autumn Labs Domain Security
  slug: autumn-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: autumn-labs-factory-data-pull
  slug: autumn-labs-factory-data-pull
  url: https://artifacts.apis.io/autumn-labs/skills/autumn-labs-factory-data-pull.md
slug: autumn-labs
tags:
- Company
- Manufacturing
- Industrial IoT
- Factory Analytics
- Statistical Process Control
- Manufacturing Execution
- Robotics
- Artificial Intelligence
website: https://www.autumnlabs.io/
---
