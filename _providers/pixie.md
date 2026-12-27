---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Pixie Agentic Access
  operation_count: 4
  slug: pixie-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- description: Python-dialect domain-specific language and API for querying and analyzing telemetry data collected by Pixie within a Kubernetes cluster. PxL scripts allow developers to filter, aggregate, and visuali
  name: Pixie PxL Script API
  slug: pixie-pxl-api
- description: Plugin API that allows configuring PxL scripts to export observability data from Pixie at regularly scheduled intervals to external systems. Supports integrations including a Grafana datasource plugin
  name: Pixie Plugin System API
  slug: pixie-plugin-api
- baseURL: https://work.withpixie.ai
  baseurl_source: spec
  description: Operations for listing and inspecting Pixie-instrumented Kubernetes clusters connected to the Pixie Cloud.
  name: Pixie Clusters API
  slug: pixie-clusters-api
- baseURL: https://work.withpixie.ai
  baseurl_source: spec
  description: Health and status endpoints for the Pixie service.
  name: Pixie Health API
  slug: pixie-health-api
- baseURL: https://work.withpixie.ai
  baseurl_source: spec
  description: Operations for executing PxL scripts against a cluster and retrieving telemetry query results.
  name: Pixie Scripts API
  slug: pixie-scripts-api
artifact_total: 19
collections:
- collection_type: open
  name: Pixie Clusters API
  slug: open-pixie-clusters-api
- collection_type: open
  name: Pixie Clusters Health API
  slug: open-pixie-health-api
- collection_type: open
  name: Pixie Clusters Scripts API
  slug: open-pixie-scripts-api
- collection_type: open
  name: Pixie API
  slug: open-pixie
common:
- group: commercial
  href: https://artifacts.apis.io/pixie/plans/pixie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pixie-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pixie/rate-limits/pixie-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pixie-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pixie/finops/pixie-finops.yml
  title: ''
  type: FinOps
  url: finops/pixie-finops.yml
- group: other
  href: https://artifacts.apis.io/pixie/capabilities/pixie-capability-edges.yml
  title: Pixie Business Capability Map
  type: CapabilityMap
  url: capabilities/pixie-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.px.dev
- group: docs
  title: ''
  type: APIReference
  url: https://docs.px.dev/reference/api/overview/
- group: operate
  title: ''
  type: Support
  url: https://px.dev/community/
- group: build
  href: https://artifacts.apis.io/pixie/packages/pixie-packages.yml
  title: ''
  type: Packages
  url: packages/pixie-packages.yml
- group: build
  href: https://artifacts.apis.io/pixie/packages/pixie-packages.yml
  title: ''
  type: SDKs
  url: packages/pixie-packages.yml
- group: build
  href: https://artifacts.apis.io/pixie/cli/pixie-cli.yml
  title: ''
  type: CLI
  url: cli/pixie-cli.yml
- group: design
  href: https://artifacts.apis.io/pixie/conventions/pixie-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pixie-conventions.yml
- group: operate
  href: https://artifacts.apis.io/pixie/changelog/pixie-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pixie-changelog.yml
- group: design
  href: https://artifacts.apis.io/pixie/conformance/pixie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pixie-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pixie/well-known/pixie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pixie-well-known.yml
- group: agent
  href: https://artifacts.apis.io/pixie/llms/pixie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pixie-llms.txt
- group: agent
  href: https://artifacts.apis.io/pixie/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/pixie-io/pixie/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/pixie-io/pixie/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/pixie-io/pixie/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/pixie-io/pixie/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/pixie-io/pixie/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/pixie-io/pixie/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/pixie/agentic-access/pixie-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pixie-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pixie/security/pixie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pixie-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pixie/authentication/pixie-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pixie-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pixieai
- group: company
  title: ''
  type: Website
  url: https://px.dev/
- group: design
  href: https://artifacts.apis.io/pixie/json-ld/pixie-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pixie-context.jsonld
- group: docs
  href: https://artifacts.apis.io/pixie/json-schema/pixie-pxl-script-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/pixie-pxl-script-schema.json
- group: docs
  href: https://artifacts.apis.io/pixie/json-schema/pixie-plugin-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/pixie-plugin-schema.json
- group: docs
  title: ''
  type: Documentation
  url: https://docs.px.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.px.dev/installing-pixie/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pixie-io
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/pixie-io/pixie
- group: company
  title: ''
  type: Blog
  url: https://blog.px.dev/
- group: operate
  title: ''
  type: Community
  url: https://px.dev/community/
- group: operate
  title: ''
  type: Slack
  url: https://slackin.px.dev/
- group: commercial
  href: https://artifacts.apis.io/pixie/terms/pixie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pixie-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/pixie/data-license/pixie-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pixie-data-license.yml
created: '2026-03-16'
description: Pixie is a Kubernetes observability platform that uses eBPF to automatically collect telemetry data including full-body application requests, resource and network metrics, and application profiles without manual instrumentation.
finops:
- has_sources: true
  method: generated
  name: Pixie Finops
  primary_unit: ''
  service_category: Observability
  slug: pixie-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pixie.png
json_schemas:
- name: Pixie Plugin Configuration
  property_count: 7
  slug: pixie-plugin
- name: Pixie PxL Script
  property_count: 10
  slug: pixie-pxl-script
jsonld:
- class_count: 0
  name: Pixie Context
  property_count: 7
  slug: pixie-context
layout: provider
modified: '2026-05-19'
name: Pixie
nav: Providers
network: true
overview: 'Pixie publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Clusters API, Health API, Scripts API, and 2 more. Tagged areas include eBPF, Kubernetes, Monitoring, and Observability.


  The Pixie catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pixie''s developer surface includes API reference, support, CLI, changelog, authentication, documentation, getting-started guide, and 32 more developer resources.'
plans:
- name: Pixie Plans Pricing
  plan_count: 1
  slug: pixie-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: Pixie Rate Limits
  slug: pixie-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Pixie — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: pixie-jsonschema-spectral-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    - against: base
      contribution: 5.49
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.13
  coverage:
    artifact_dirs: 31
    catalog_earned: 44.7
    catalog_earned_first_party: 0.0
    catalog_gap: 70.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 14.4
    contract_quality: 66.4
    developer_ergonomics: 73.8
    discoverability: 55.4
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 100.0
  previous_composite: 50.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pixie/pixie-2026-06-20T191740.png
security:
- kind: authentication
  name: Pixie Authentication
  slug: pixie-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Pixie Domain Security
  slug: pixie-domain-security
  summary_line: TLSv1.3 · HSTS
slug: pixie
tags:
- eBPF
- Kubernetes
- Monitoring
- Observability
website: https://px.dev/
---
