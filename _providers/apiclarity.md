---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - finops
  - authentication
  - rate-limits
  - security
  - sandbox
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 46
  human_in_the_loop: 19
  name: APIClarity Agentic Access
  operation_count: 100
  slug: apiclarity-agentic-access
  summary_line: 100 operations · 46 acting · 19 human-in-the-loop
api_count: 12
apis:
- baseURL: https://apiclarity-server/api
  baseurl_source: declared
  description: Control-plane endpoints for trace sources and discovered APIs.
  name: APIClarity Control API
  slug: apiclarity-control-api
- baseURL: https://apiclarity-server/api
  baseurl_source: declared
  description: Enabled features in the deployment.
  name: APIClarity Features API
  slug: apiclarity-features-api
- baseURL: https://apiclarity-server/api
  baseurl_source: declared
  description: The ApiEvents API from APIClarity — 4 operation(s) for apievents.
  name: APIClarity API Events API
  slug: apiclarity-apievents-api
- baseURL: https://apiclarity-server/api
  baseurl_source: declared
  description: The ApiFindings API from APIClarity — 2 operation(s) for apifindings.
  name: APIClarity API Findings API
  slug: apiclarity-apifindings-api
- baseURL: https://apiclarity-server/api
  baseurl_source: declared
  description: The ApiInventory API from APIClarity — 11 operation(s) for apiinventory.
  name: APIClarity API Inventory API
  slug: apiclarity-apiinventory-api
- baseURL: https://apiclarity-server/api
  baseurl_source: declared
  description: The bfla API from APIClarity — 16 operation(s) for bfla.
  name: APIClarity Bfla API
  slug: apiclarity-bfla-api
- baseURL: https://apiclarity-server/api
  baseurl_source: declared
  description: The Dashboard API from APIClarity — 3 operation(s) for dashboard.
  name: APIClarity Dashboard API
  slug: apiclarity-dashboard-api
- baseURL: https://apiclarity-server/api
  baseurl_source: declared
  description: The Enable API from APIClarity — 1 operation(s) for enable.
  name: APIClarity Enable API
  slug: apiclarity-enable-api
- baseURL: https://apiclarity-server/api
  baseurl_source: declared
  description: The EventAnnotations API from APIClarity — 1 operation(s) for eventannotations.
  name: APIClarity Event Annotations API
  slug: apiclarity-eventannotations-api
- baseURL: https://apiclarity-server/api
  baseurl_source: declared
  description: The fuzzer API from APIClarity — 8 operation(s) for fuzzer.
  name: APIClarity Fuzzer API
  slug: apiclarity-fuzzer-api
- baseURL: https://apiclarity-server/api
  baseurl_source: declared
  description: The HostsToTrace API from APIClarity — 1 operation(s) for hoststotrace.
  name: APIClarity Hosts To Trace API
  slug: apiclarity-hoststotrace-api
- baseURL: https://apiclarity-server/api
  baseurl_source: declared
  description: The local-bfla API from APIClarity — 10 operation(s) for local-bfla.
  name: APIClarity Local Bfla API
  slug: apiclarity-local-bfla-api
- baseURL: https://apiclarity-server/api
  baseurl_source: declared
  description: The local-fuzzer API from APIClarity — 10 operation(s) for local-fuzzer.
  name: APIClarity Local Fuzzer API
  slug: apiclarity-local-fuzzer-api
- baseURL: https://apiclarity-server/api
  baseurl_source: declared
  description: The Modules API from APIClarity — 14 operation(s) for modules.
  name: APIClarity Modules API
  slug: apiclarity-modules-api
- baseURL: https://apiclarity-server/api
  baseurl_source: declared
  description: The Notification API from APIClarity — 1 operation(s) for notification.
  name: APIClarity Notification API
  slug: apiclarity-notification-api
- baseURL: https://apiclarity-server/api
  baseurl_source: declared
  description: The Start API from APIClarity — 1 operation(s) for start.
  name: APIClarity Start API
  slug: apiclarity-start-api
- baseURL: https://apiclarity-server/api
  baseurl_source: declared
  description: The State API from APIClarity — 1 operation(s) for state.
  name: APIClarity State API
  slug: apiclarity-state-api
- baseURL: https://apiclarity-server/api
  baseurl_source: declared
  description: The Stop API from APIClarity — 1 operation(s) for stop.
  name: APIClarity Stop API
  slug: apiclarity-stop-api
- baseURL: https://apiclarity-server/api
  baseurl_source: declared
  description: The Telemetry API from APIClarity — 1 operation(s) for telemetry.
  name: APIClarity Telemetry API
  slug: apiclarity-telemetry-api
- baseURL: https://apiclarity-server/api
  baseurl_source: declared
  description: The Version API from APIClarity — 1 operation(s) for version.
  name: APIClarity Version API
  slug: apiclarity-version-api
- baseURL: https://apiclarity-server/api
  baseurl_source: declared
  description: The API Usage API from APIClarity — 1 operation(s) for api usage.
  name: APIClarity API Usage API
  slug: apiclarity-api-usage-api
artifact_total: 49
asyncapis:
- description: ''
  name: Apiclarity Notifications Webhooks
  slug: apiclarity-notifications-webhooks
collections:
- collection_type: open
  name: APIClarity API Events API
  slug: open-apiclarity-api-events-api
- collection_type: open
  name: APIClarity API Events API Inventory API
  slug: open-apiclarity-api-inventory-api
- collection_type: open
  name: APIClarity API Events Control API
  slug: open-apiclarity-control-api
- collection_type: open
  name: APIClarity API Events Features API
  slug: open-apiclarity-features-api
- collection_type: open
  name: APIClarity API
  slug: open-apiclarity
common:
- group: commercial
  href: https://artifacts.apis.io/apiclarity/finops/apiclarity-finops.yml
  title: ''
  type: FinOps
  url: finops/apiclarity-finops.yml
- group: other
  href: https://artifacts.apis.io/apiclarity/capabilities/apiclarity-capability-edges.yml
  title: APIClarity Business Capability Map
  type: CapabilityMap
  url: capabilities/apiclarity-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/apiclarity/overlays/apiclarity-api-events-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apiclarity-api-events-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/apiclarity/overlays/apiclarity-api-inventory-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apiclarity-api-inventory-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/apiclarity/overlays/apiclarity-bfla-module-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apiclarity-bfla-module-overlay.yaml
- group: other
  href: https://artifacts.apis.io/apiclarity/overlays/apiclarity-fuzzer-module-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apiclarity-fuzzer-module-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/apiclarity/skills/apiclarity-run-a-fuzz-test.md
  title: ''
  type: AgentSkill
  url: skills/apiclarity-run-a-fuzz-test.md
- group: other
  href: https://artifacts.apis.io/apiclarity/overlays/apiclarity-trace-analyzer-module-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apiclarity-trace-analyzer-module-overlay.yaml
- group: other
  href: https://artifacts.apis.io/apiclarity/overlays/apiclarity-spec-differ-module-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apiclarity-spec-differ-module-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/apiclarity/skills/apiclarity-hunt-shadow-and-zombie-apis.md
  title: ''
  type: AgentSkill
  url: skills/apiclarity-hunt-shadow-and-zombie-apis.md
- group: other
  href: https://artifacts.apis.io/apiclarity/overlays/apiclarity-spec-reconstructor-module-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apiclarity-spec-reconstructor-module-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/apiclarity/skills/apiclarity-reconstruct-and-approve-a-spec.md
  title: ''
  type: AgentSkill
  url: skills/apiclarity-reconstruct-and-approve-a-spec.md
- group: other
  href: https://artifacts.apis.io/apiclarity/overlays/apiclarity-plugins-telemetry-swagger-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apiclarity-plugins-telemetry-swagger-overlay.yaml
- group: other
  href: https://artifacts.apis.io/apiclarity/overlays/apiclarity-notifications-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apiclarity-notifications-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/apiclarity/agentic-access/apiclarity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apiclarity-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/apiclarity/packages/apiclarity-packages.yml
  title: ''
  type: Packages
  url: packages/apiclarity-packages.yml
- group: build
  href: https://artifacts.apis.io/apiclarity/packages/apiclarity-packages.yml
  title: ''
  type: SDKs
  url: packages/apiclarity-packages.yml
- group: design
  href: https://artifacts.apis.io/apiclarity/conventions/apiclarity-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apiclarity-conventions.yml
- group: design
  href: https://artifacts.apis.io/apiclarity/conformance/apiclarity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apiclarity-conformance.yml
- group: design
  href: https://artifacts.apis.io/apiclarity/errors/apiclarity-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apiclarity-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apiclarity/lifecycle/apiclarity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apiclarity-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/apiclarity/changelog/apiclarity-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/apiclarity-changelog.yml
- group: start
  href: https://artifacts.apis.io/apiclarity/sandbox/apiclarity-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/apiclarity-sandbox.yml
- group: design
  href: https://artifacts.apis.io/apiclarity/data-model/apiclarity-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apiclarity-data-model.yml
- group: design
  href: https://artifacts.apis.io/apiclarity/asyncapi/apiclarity-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/apiclarity-notifications-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/apiclarity/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/apiclarity/llms/apiclarity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apiclarity-llms.txt
- group: agent
  href: https://artifacts.apis.io/apiclarity/mcp/apiclarity-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/apiclarity-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/apiclarity/plans/apiclarity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apiclarity-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apiclarity/rate-limits/apiclarity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apiclarity-rate-limits.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/openclarity/apiclarity#getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/openclarity/apiclarity/tree/master/api3
- group: operate
  title: ''
  type: Support
  url: https://github.com/openclarity/apiclarity/issues
- group: auth
  href: https://artifacts.apis.io/apiclarity/security/apiclarity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apiclarity-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apiclarity/authentication/apiclarity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apiclarity-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://github.com/openclarity/apiclarity
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openclarity
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/openclarity/apiclarity
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/openclarity/apiclarity#readme
- group: operate
  title: ''
  type: Issues
  url: https://github.com/openclarity/apiclarity/issues
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/openclarity/apiclarity/releases
- group: commercial
  title: ''
  type: License
  url: https://github.com/openclarity/apiclarity/blob/master/LICENSE
- group: operate
  title: ''
  type: Slack
  url: https://outshift.slack.com
- group: commercial
  href: https://artifacts.apis.io/apiclarity/terms/apiclarity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apiclarity-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/apiclarity/data-license/apiclarity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apiclarity-data-license.yml
created: '2026-03-26'
description: 'APIClarity is an open source (Apache-2.0) API security and observability tool that captures API traffic in a Kubernetes environment, reconstructs OpenAPI specifications from what it observes, and detects shadow APIs, zombie APIs, specification drift and broken function-level authorization. It integrates with Istio, Kong, Tyk, Kuma, a tap DaemonSet and an OpenTelemetry Collector as traffic sources, and ships as a Helm chart you deploy into your own cluster — there is no hosted service, no vendor account and no vendor API host. It was part of the OpenClarity project. APIClarity has reached end of life: the source repository was archived read-only by its owner on 2026-05-29, the last release was v0.14.5 on 2023-05-05, and both project websites (openclarity.io and apiclarity.io) now return HTTP 404. The source, the eleven published specifications, the Helm chart repository and the container images all remain publicly readable, which is what this profile is built from.'
features:
- description: Automatically reconstruct OpenAPI specifications from observed live API traffic without code instrumentation.
  name: OpenAPI Spec Reconstruction
- description: Identify undocumented shadow APIs being called in production that are not reflected in official specifications.
  name: Shadow API Detection
- description: Detect deprecated or decommissioned API endpoints still receiving traffic in production.
  name: Zombie API Detection
- description: Compare observed API behavior against documented specifications to identify drifts, changes, and violations.
  name: API Diff Analysis
- description: Generate security findings and alerts based on API traffic analysis and specification violations.
  name: API Security Alerts
- description: Deploy as a sidecar or via Helm charts for integration with Kubernetes service meshes and API gateways.
  name: Kubernetes Integration
- description: Automatically build and maintain an inventory of all APIs discovered in the environment.
  name: API Inventory
finops:
- has_sources: false
  method: generated
  name: APIClarity Finops
  primary_unit: request
  service_category: API
  slug: apiclarity-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apiclarity.png
layout: provider
modified: '2026-09-04'
name: APIClarity
nav: Providers
network: true
overview: 'APIClarity publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Control API, Features API, API Events API, and 18 more. Tagged areas include API Observability, API Security, API Traffic Analysis, Cisco, and Kubernetes.


  The APIClarity catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  APIClarity''s developer surface includes changelog, sandbox, getting-started guide, API reference, support, authentication, documentation, and 38 more developer resources.'
plans:
- name: APIClarity Plans Pricing
  plan_count: 0
  slug: apiclarity-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: APIClarity Rate Limits
  slug: apiclarity-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: APIClarity API Rules
  rule_count: 35
  severity_counts:
    error: 22
    hint: 0
    info: 3
    warn: 10
  slug: apiclarity-rules
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.74
  coverage:
    artifact_dirs: 32
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 45.9
    developer_ergonomics: 59.9
    discoverability: 78.6
    operational_transparency: 26.2
  previous_composite: 36.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apiclarity/apiclarity-2026-06-20T172238.png
security:
- kind: authentication
  name: APIClarity Authentication
  slug: apiclarity-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: APIClarity Domain Security
  slug: apiclarity-domain-security
  summary_line: no transport/DNS hardening detected
skill_count: 3
skills:
- name: apiclarity-hunt-shadow-and-zombie-apis
  slug: apiclarity-hunt-shadow-and-zombie-apis
  url: https://artifacts.apis.io/apiclarity/skills/apiclarity-hunt-shadow-and-zombie-apis.md
- name: apiclarity-reconstruct-and-approve-a-spec
  slug: apiclarity-reconstruct-and-approve-a-spec
  url: https://artifacts.apis.io/apiclarity/skills/apiclarity-reconstruct-and-approve-a-spec.md
- name: apiclarity-run-a-fuzz-test
  slug: apiclarity-run-a-fuzz-test
  url: https://artifacts.apis.io/apiclarity/skills/apiclarity-run-a-fuzz-test.md
slug: apiclarity
tags:
- API Observability
- API Security
- API Traffic Analysis
- Cisco
- Kubernetes
- Open Source
- OpenAPI Reconstruction
- Open Clarity
- Service Mesh
- Shadow APIs
use_cases:
- description: Discover all APIs running in a Kubernetes environment including undocumented and shadow APIs.
  name: API Discovery
- description: Assess API security by detecting shadow APIs, spec violations, and suspicious traffic patterns.
  name: API Security Posture Assessment
- description: Generate OpenAPI specifications from live traffic for APIs that lack formal documentation.
  name: API Specification Generation
- description: Enforce API consistency by detecting deviations between actual API behavior and official specifications.
  name: API Governance
- description: Investigate API security incidents using traffic analysis, API inventory, and spec diff data.
  name: Incident Response
---
