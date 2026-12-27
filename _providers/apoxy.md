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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://{project-id}.api.apoxy.dev
  baseurl_source: declared
  description: Kubernetes-style HTTP API served by each Apoxy project's apiserver for gateways, routes, backends, proxies, domains, tunnels, edge functions, compute services and the Metrics API, authenticated with a
  name: Apoxy Platform API
  slug: reference-api
- baseURL: https://{kubernetes-apiserver}
  baseurl_source: declared
  description: Kubernetes custom resources for CLRK (Cognitive Loop Runtime for Kubernetes), Apoxy's runtime for running AI agents in sandboxes with egress policy, credential injection, LLM spend caps and OTLP telem
  name: Apoxy CLRK API
  slug: clrk-api
- description: Remote Model Context Protocol server (StreamableHTTP) that lets AI assistants such as Claude Code query a project's Envoy proxy access logs with PRQL through the describe_schema and query tools; requi
  name: Apoxy MCP Server
  slug: mcp-server
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/apoxy/capabilities/apoxy-capability-edges.yml
  title: Apoxy Business Capability Map
  type: CapabilityMap
  url: capabilities/apoxy-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/apoxy/cli/apoxy-cli.yml
  title: ''
  type: CLI
  url: cli/apoxy-cli.yml
- group: auth
  href: https://artifacts.apis.io/apoxy/scopes/apoxy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/apoxy-scopes.yml
- group: agent
  href: https://artifacts.apis.io/apoxy/llms/apoxy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apoxy-llms.txt
- group: operate
  href: https://artifacts.apis.io/apoxy/rate-limits/apoxy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apoxy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apoxy/plans/apoxy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apoxy-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/apoxy/rules/apoxy-rules.yml
  title: ''
  type: Spectral
  url: rules/apoxy-rules.yml
- group: design
  href: https://artifacts.apis.io/apoxy/json-ld/apoxy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apoxy-context.jsonld
- group: design
  href: https://artifacts.apis.io/apoxy/vocabulary/apoxy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apoxy-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/apoxy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/apoxy/data-model/apoxy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apoxy-data-model.yml
- group: operate
  href: https://artifacts.apis.io/apoxy/changelog/apoxy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/apoxy-changelog.yml
- group: design
  href: https://artifacts.apis.io/apoxy/conventions/apoxy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apoxy-conventions.yml
- group: start
  href: https://artifacts.apis.io/apoxy/sandbox/apoxy-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/apoxy-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/apoxy/security/apoxy-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/apoxy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apoxy/authentication/apoxy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apoxy-authentication.yml
- group: design
  href: https://artifacts.apis.io/apoxy/lifecycle/apoxy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apoxy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/apoxy/errors/apoxy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apoxy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apoxy/conformance/apoxy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apoxy-conformance.yml
- group: auth
  href: https://artifacts.apis.io/apoxy/well-known/apoxy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apoxy-security.txt
- group: agent
  href: https://artifacts.apis.io/apoxy/well-known/apoxy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apoxy-well-known.yml
- group: other
  href: https://artifacts.apis.io/apoxy/hosts/apoxy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apoxy-hosts.yml
- group: build
  href: https://artifacts.apis.io/apoxy/integrations/apoxy-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/apoxy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/apoxy/vendors/apoxy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apoxy-vendors.yml
- group: build
  href: https://artifacts.apis.io/apoxy/packages/apoxy-packages.yml
  title: ''
  type: SDKs
  url: packages/apoxy-packages.yml
- group: build
  href: https://artifacts.apis.io/apoxy/packages/apoxy-packages.yml
  title: ''
  type: Packages
  url: packages/apoxy-packages.yml
- group: auth
  href: https://artifacts.apis.io/apoxy/security/apoxy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apoxy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apoxy/security/apoxy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apoxy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apoxy.dev
- group: docs
  title: ''
  type: Documentation
  url: https://apoxy.dev/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://apoxy.dev/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://apoxy.dev/docs/getting-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://apoxy.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apoxy-dev
- group: commercial
  title: ''
  type: Pricing
  url: https://apoxy.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://dashboard.apoxy.dev
- group: start
  title: ''
  type: SignUp
  url: https://apoxy.dev/start
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apoxy.dev/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apoxy.dev/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://apoxy.dev/docs/changelog
- group: operate
  title: ''
  type: Support
  url: https://slack.apoxy.dev
- group: operate
  title: ''
  type: StatusPage
  url: https://apoxy.openstatus.dev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apoxy/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://apoxy.dev/docs/llms.txt
created: '2026-12-09'
description: Apoxy (Apoxy, Inc.) is an open-source edge and connectivity platform built on Envoy, Kubernetes API infrastructure and QUIC tunneling. It combines an API gateway configured with the Kubernetes Gateway API, an edge compute runtime for JavaScript, TypeScript and WebAssembly, and secure tunnels and VPC networking that join clusters, cloud VMs and agent sandboxes into one private network. Apoxy Cloud is the managed offering; each project exposes a Kubernetes-style HTTP API, a Metrics API and a remote MCP server for querying proxy logs. Backed by Y Combinator.
image: https://apoxy.dev/og-default.png
json_schemas:
- name: GetApisMetricsApoxyDevV1Alpha1MetricsNameSeriesResponse
  property_count: 17
  slug: apoxy-get-apis-metrics-apoxy-dev-v1-alpha1-metrics-name-series-response
- name: PostApisClrkApoxyDevV1Alpha1NamespacesNamespaceBackendsReque
  property_count: 6
  slug: apoxy-post-apis-clrk-apoxy-dev-v1-alpha1-namespaces-namespace-backends-reque
- name: PostApisClrkApoxyDevV1Alpha1NamespacesNamespaceCredentialinj
  property_count: 7
  slug: apoxy-post-apis-clrk-apoxy-dev-v1-alpha1-namespaces-namespace-credentialinj
- name: PostApisClrkApoxyDevV1Alpha1NamespacesNamespaceDaemonagentsR
  property_count: 7
  slug: apoxy-post-apis-clrk-apoxy-dev-v1-alpha1-namespaces-namespace-daemonagents-r
- name: PostApisComputeApoxyDevV1Alpha1ServicerevisionsRequest
  property_count: 7
  slug: apoxy-post-apis-compute-apoxy-dev-v1-alpha1-servicerevisions-request
- name: PostApisCoreApoxyDevV1Alpha2CloudmonitoringintegrationsReque
  property_count: 4
  slug: apoxy-post-apis-core-apoxy-dev-v1-alpha2-cloudmonitoringintegrations-reque
- name: PostApisCoreApoxyDevV1Alpha3DomainsRequest
  property_count: 6
  slug: apoxy-post-apis-core-apoxy-dev-v1-alpha3-domains-request
- name: PutApisClrkApoxyDevV1Alpha1NamespacesNamespaceBackendsNameRe
  property_count: 6
  slug: apoxy-put-apis-clrk-apoxy-dev-v1-alpha1-namespaces-namespace-backends-name-re
- name: PutApisClrkApoxyDevV1Alpha1NamespacesNamespaceCredentialinje
  property_count: 7
  slug: apoxy-put-apis-clrk-apoxy-dev-v1-alpha1-namespaces-namespace-credentialinje
- name: PutApisClrkApoxyDevV1Alpha1NamespacesNamespaceDaemonagentsNa
  property_count: 7
  slug: apoxy-put-apis-clrk-apoxy-dev-v1-alpha1-namespaces-namespace-daemonagents-na
- name: PutApisComputeApoxyDevV1Alpha1ServicerevisionsNameRequest
  property_count: 7
  slug: apoxy-put-apis-compute-apoxy-dev-v1-alpha1-servicerevisions-name-request
- name: PutApisCoreApoxyDevV1Alpha3DomainsNameRequest
  property_count: 6
  slug: apoxy-put-apis-core-apoxy-dev-v1-alpha3-domains-name-request
jsonld:
- class_count: 120
  name: Apoxy Context
  property_count: 42
  slug: apoxy-context
layout: provider
mcp_servers:
- description: Remote MCP server that lets AI assistants query a project's Envoy proxy access logs with PRQL.
  name: Apoxy MCP server
  slug: apoxy-mcp-server
modified: '2026-12-09'
name: Apoxy
nav: Providers
network: true
overview: 'Apoxy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Platform API, CLRK API, and 1 more. Tagged areas include Company, API Gateway, Edge Computing, Envoy, and Kubernetes.


  The Apoxy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Apoxy''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 37 more developer resources.'
plans:
- name: Apoxy Plans Pricing
  plan_count: 3
  slug: apoxy-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 4
  name: Apoxy Rate Limits
  slug: apoxy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Apoxy API Rules
  rule_count: 47
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 5
  slug: apoxy-rules
scopes:
- name: Apoxy Scopes
  scope_count: 1
  slug: apoxy-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 58.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    base: 54.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.2
  coverage:
    artifact_dirs: 32
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 29.5
    developer_ergonomics: 71.5
    discoverability: 85.0
    operational_transparency: 71.4
  previous_composite: 58.2
  provenance:
    conformance: derived
    contracts:
      callable: 50.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Apoxy Authentication
  slug: apoxy-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Apoxy Domain Security
  slug: apoxy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apoxy Vulnerability Disclosure
  slug: apoxy-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: apoxy-query
  slug: apoxy-query
  url: https://artifacts.apis.io/apoxy/skills/apoxy-query.md
- name: apoxy-read-gateway-metrics
  slug: apoxy-read-gateway-metrics
  url: https://artifacts.apis.io/apoxy/skills/apoxy-read-gateway-metrics.md
- name: apoxy-route-traffic-to-backend
  slug: apoxy-route-traffic-to-backend
  url: https://artifacts.apis.io/apoxy/skills/apoxy-route-traffic-to-backend.md
slug: apoxy
tags:
- Company
- API Gateway
- Edge Computing
- Envoy
- Kubernetes
- Networking
- Tunneling
- MCP
- Observability
website: https://apoxy.dev
---
