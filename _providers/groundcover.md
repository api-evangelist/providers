---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: true
    oss_license_coverage: most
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
  score: 52.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The groundcover platform REST API. Data query endpoints run gcQL pipelines against logs (POST /api/logs/v2/search), trace spans (POST /api/traces/v2/search) and Kubernetes events (POST /api/k8s/v2/eve
  name: Groundcover
  slug: groundcover
artifact_total: 11
asyncapis:
- description: ''
  name: Groundcover Webhooks
  slug: groundcover-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/groundcover/finops/groundcover-finops.yml
  title: ''
  type: FinOps
  url: finops/groundcover-finops.yml
- group: auth
  href: https://artifacts.apis.io/groundcover/security/groundcover-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/groundcover-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/groundcover/security/groundcover-trust-center.yml
  title: ''
  type: Compliance
  url: security/groundcover-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/groundcover/security/groundcover-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groundcover-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/groundcover-com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/groundcover-com
- group: company
  title: ''
  type: Website
  url: https://www.groundcover.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.groundcover.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.groundcover.com/use-groundcover/remote-access-and-apis/api-examples
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.groundcover.com/getting-started/5-quick-steps-to-get-you-started
- group: operate
  title: ''
  type: Support
  url: https://www.groundcover.com/support-plans
- group: commercial
  title: ''
  type: Pricing
  url: https://www.groundcover.com/pricing
- group: commercial
  href: https://artifacts.apis.io/groundcover/plans/groundcover-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/groundcover-plans-pricing.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.groundcover.com/start
- group: start
  title: ''
  type: Login
  url: https://app.groundcover.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.groundcover.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.groundcover.com/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://www.groundcover.com/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.groundcover.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/groundcover/llms/groundcover-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/groundcover-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.groundcover.com/blog
- group: operate
  href: https://artifacts.apis.io/groundcover/changelog/groundcover-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/groundcover-changelog.yml
- group: design
  href: https://artifacts.apis.io/groundcover/lifecycle/groundcover-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/groundcover-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/groundcover/lifecycle/groundcover-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/groundcover-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/groundcover/mcp/groundcover-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/groundcover-mcp.yml
- group: build
  href: https://artifacts.apis.io/groundcover/mcp/groundcover-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/groundcover-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/groundcover/packages/groundcover-packages.yml
  title: ''
  type: Packages
  url: packages/groundcover-packages.yml
- group: build
  href: https://artifacts.apis.io/groundcover/packages/groundcover-packages.yml
  title: ''
  type: SDKs
  url: packages/groundcover-packages.yml
- group: build
  href: https://artifacts.apis.io/groundcover/cli/groundcover-cli.yml
  title: ''
  type: CLI
  url: cli/groundcover-cli.yml
- group: start
  href: https://artifacts.apis.io/groundcover/sandbox/groundcover-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/groundcover-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/groundcover/well-known/groundcover-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/groundcover-well-known.yml
- group: auth
  href: https://artifacts.apis.io/groundcover/scopes/groundcover-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/groundcover-scopes.yml
- group: auth
  href: https://artifacts.apis.io/groundcover/authentication/groundcover-authentication.yml
  title: ''
  type: Authentication
  url: authentication/groundcover-authentication.yml
- group: design
  href: https://artifacts.apis.io/groundcover/conformance/groundcover-conformance.yml
  title: ''
  type: Conformance
  url: conformance/groundcover-conformance.yml
- group: design
  href: https://artifacts.apis.io/groundcover/asyncapi/groundcover-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/groundcover-webhooks.yml
- group: design
  href: https://artifacts.apis.io/groundcover/errors/groundcover-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/groundcover-problem-types.yml
- group: design
  href: https://artifacts.apis.io/groundcover/conventions/groundcover-conventions.yml
  title: ''
  type: Conventions
  url: conventions/groundcover-conventions.yml
- group: design
  href: https://artifacts.apis.io/groundcover/data-model/groundcover-data-model.yml
  title: ''
  type: DataModel
  url: data-model/groundcover-data-model.yml
- group: operate
  href: https://artifacts.apis.io/groundcover/rate-limits/groundcover-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/groundcover-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/groundcover/terms/groundcover-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/groundcover-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/groundcover/privacy/groundcover-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/groundcover-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/groundcover/eligibility/groundcover-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/groundcover-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/groundcover/ai-preferences/groundcover-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/groundcover-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/groundcover/data-license/groundcover-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/groundcover-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/groundcover-com/claude-plugin-groundcover
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/groundcover-com/cursor-plugin-groundcover
created: '2026-03-27'
description: groundcover is a cloud-native observability platform that uses eBPF for zero-instrumentation monitoring of Kubernetes and Linux workloads, covering logs, metrics, traces, Kubernetes events, real user monitoring, synthetics and AI/LLM observability. Its BYOC (bring your own cloud) architecture keeps the data plane inside the customer's own VPC, which lets it price per monitored host rather than per ingested byte. Programmatic access is delivered through a REST API at api.groundcover.com (gcQL search endpoints for logs, traces and Kubernetes events, a Prometheus-compatible metrics API, and management endpoints for monitors, silences, ingestion keys and pipelines), a remote MCP server at mcp.groundcover.com for agents, official Go, Python and TypeScript SDKs, a CLI, and Terraform, Pulumi and Crossplane providers.
finops:
- has_sources: true
  method: derived
  name: Groundcover Finops
  primary_unit: host
  service_category: ''
  slug: groundcover-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/groundcover.png
layout: provider
mcp_servers:
- description: groundcover publishes a first-party hosted (remote) MCP server that brings live observability data — logs, traces, Kubernetes events, live entity state, monitor issues, monitor definitions and metrics
  name: groundcover MCP Server
  slug: groundcover-mcp-server
modified: '2026-08-29'
name: Groundcover
nav: Providers
network: true
overview: 'Groundcover is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AIOps, Observability, Kubernetes, eBPF, and Monitoring.


  The Groundcover catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Groundcover''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, engineering blog, and 39 more developer resources.'
plans:
- name: Groundcover Plans Pricing
  plan_count: 4
  slug: groundcover-plans-pricing
- name: Groundcover Price Estimates
  plan_count: 0
  slug: groundcover-price-estimates
random_paper: 38
rate_limits:
- limit_count: 2
  name: Groundcover Rate Limits
  slug: groundcover-rate-limits
scopes:
- name: Groundcover Scopes
  scope_count: 1
  slug: groundcover-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 63.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    base: 60.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.54
  coverage:
    artifact_dirs: 33
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 76.0
    discoverability: 75.0
    operational_transparency: 52.4
  previous_composite: 63.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/groundcover/groundcover-2026-06-20T182415.png
security:
- kind: authentication
  name: Groundcover Authentication
  slug: groundcover-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Groundcover Domain Security
  slug: groundcover-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Groundcover Trust Center
  slug: groundcover-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
slug: groundcover
tags:
- AIOps
- Observability
- Kubernetes
- eBPF
- Monitoring
- Logs
- Traces
- Metrics
- OpenTelemetry
- MCP
website: https://www.groundcover.com
---
