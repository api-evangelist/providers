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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ambient Mesh provides a sidecar-less service mesh via the Kubernetes Gateway API and Istio ambient mode. It exposes configuration APIs for traffic management, security policies, resilience settings, a
  name: Ambient Mesh
  slug: ambient-mesh
artifact_total: 26
common:
- group: commercial
  href: https://artifacts.apis.io/ambient-mesh/plans/ambient-mesh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ambient-mesh-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ambient-mesh/rate-limits/ambient-mesh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ambient-mesh-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ambient-mesh/finops/ambient-mesh-finops.yml
  title: ''
  type: FinOps
  url: finops/ambient-mesh-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/istio/istio/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/istio/istio/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/istio/istio/blob/master/.github/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/istio/istio/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/istio/istio/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/ambient-mesh/security/ambient-mesh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ambient-mesh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ambientmesh.io/
- group: docs
  title: ''
  type: Documentation
  url: https://ambientmesh.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://ambientmesh.io/docs/quickstart/
- group: company
  title: ''
  type: Blog
  url: https://ambientmesh.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/istio
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/istio/istio
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ambientmesh.io/get-started/
- group: operate
  title: ''
  type: Support
  url: https://www.solo.io/istio-support
- group: agent
  href: https://artifacts.apis.io/ambient-mesh/llms/ambient-mesh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ambient-mesh-llms.txt
- group: agent
  href: https://artifacts.apis.io/ambient-mesh/mcp/ambient-mesh-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ambient-mesh-mcp.yml
- group: start
  href: https://artifacts.apis.io/ambient-mesh/sandbox/ambient-mesh-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ambient-mesh-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/ambient-mesh/authentication/ambient-mesh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ambient-mesh-authentication.yml
- group: design
  href: https://artifacts.apis.io/ambient-mesh/conventions/ambient-mesh-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ambient-mesh-conventions.yml
- group: design
  href: https://artifacts.apis.io/ambient-mesh/conventions/ambient-mesh-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ambient-mesh-conventions.yml
- group: design
  href: https://artifacts.apis.io/ambient-mesh/conformance/ambient-mesh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ambient-mesh-conformance.yml
- group: design
  href: https://artifacts.apis.io/ambient-mesh/lifecycle/ambient-mesh-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ambient-mesh-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/ambient-mesh/packages/ambient-mesh-packages.yml
  title: ''
  type: Packages
  url: packages/ambient-mesh-packages.yml
- group: build
  href: https://artifacts.apis.io/ambient-mesh/cli/ambient-mesh-cli.yml
  title: ''
  type: CLI
  url: cli/ambient-mesh-cli.yml
- group: auth
  href: https://artifacts.apis.io/ambient-mesh/security/ambient-mesh-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ambient-mesh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ambient-mesh/security/ambient-mesh-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ambient-mesh-vulnerability-disclosure.yml
created: '2026-04-19'
description: Ambient Mesh is a sidecar-less service mesh architecture built on Istio that simplifies microservices communication, enhances zero-trust security, and improves observability without requiring sidecar proxy injection. It uses a shared per-node proxy (ztunnel) for zero-trust security and optional waypoint proxies for advanced Layer 7 policies, enabling seamless migration from sidecar-based meshes with zero downtime.
features:
- description: Operates at the platform layer without sidecar proxy injection, reducing resource overhead and operational complexity while maintaining full service mesh capabilities.
  name: Sidecar-Less Architecture
- description: SPIFFE-based workload identity with automatic mutual TLS encryption between workloads, certificate management, and zero-trust network policies enforced by ztunnel.
  name: Zero-Trust Security
- description: Advanced traffic routing, load balancing, traffic splitting, mirroring, blue-green deployments, and gateway management via Kubernetes Gateway API HTTPRoute resources.
  name: Traffic Management
- description: Zone-aware load balancing, circuit breaking, outlier detection, fault injection, timeouts, and retry budgets for high-availability workloads.
  name: Resilience
- description: Distributed tracing, performance metrics via Prometheus, Kiali observability console, and HTTP observability for traffic visualization and security verification.
  name: Observability
- description: Free migration tooling for upgrading from sidecar-based architectures with automated workload analysis and risk mitigation for waypoint proxy requirements.
  name: Zero-Downtime Migration
- description: Optional per-namespace or per-workload Layer 7 proxies that provide advanced policy enforcement without requiring per-pod sidecar containers.
  name: Waypoint Proxies
finops:
- has_sources: false
  method: generated
  name: Ambient Mesh Finops
  primary_unit: request
  service_category: API
  slug: ambient-mesh-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ambient-mesh.png
integrations:
- description: Ambient Mesh is built on Istio ambient mode, using its control plane and CRDs for configuration.
  name: Istio
- description: Uses the standard Kubernetes Gateway API with HTTPRoute, Gateway, and GRPCRoute resources for traffic management.
  name: Kubernetes Gateway API
- description: Integrates with Prometheus for metrics collection and monitoring of mesh traffic and performance.
  name: Prometheus
- description: Integrates with Kiali for service mesh observability, traffic visualization, and security verification.
  name: Kiali
- description: Solo.io's Gloo Mesh provides enterprise-grade ambient mesh management for scaling across enterprise workloads.
  name: Gloo Mesh
- description: Red Hat OpenShift Service Mesh 3.x supports Istio ambient mode for OpenShift deployments.
  name: OpenShift
layout: provider
mcp_servers:
- description: Remote MCP server at search.solo.io over HTTP; 3 tools listed.
  name: Solo.io Docs MCP
  slug: solo-io-docs-mcp
modified: '2026-09-02'
name: Ambient Mesh
nav: Providers
network: true
overview: 'Ambient Mesh is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Service Mesh, Istio, Kubernetes, Zero Trust, and Observability.


  Ambient Mesh''s developer surface includes documentation, getting-started guide, engineering blog, support, sandbox, authentication, CLI, and 22 more developer resources.'
plans:
- name: Ambient Mesh Plans Pricing
  plan_count: 0
  slug: ambient-mesh-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Ambient Mesh Rate Limits
  slug: ambient-mesh-rate-limits
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 15.1
      score: 21.3
      weight: 0.15
    - against: base
      contribution: 5.8
      facet: open_source
      score: 85.0
      weight: 0.1
    base: 26.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.72
  coverage:
    artifact_dirs: 19
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 72.1
    discoverability: 66.7
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 85.0
  previous_composite: 33.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ambient-mesh/ambient-mesh-2026-06-20T171854.png
security:
- kind: authentication
  name: Ambient Mesh Authentication
  slug: ambient-mesh-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Ambient Mesh Domain Security
  slug: ambient-mesh-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Ambient Mesh Vulnerability Disclosure
  slug: ambient-mesh-vulnerability-disclosure
  summary_line: Hackerone
slug: ambient-mesh
tags:
- Service Mesh
- Istio
- Kubernetes
- Zero Trust
- Observability
- Traffic Management
- Microservices
use_cases:
- description: Enforce mutual TLS and zero-trust policies across microservices without modifying application code or injecting sidecar proxies.
  name: Microservices Security
- description: Implement advanced traffic routing, A/B testing, canary deployments, and traffic mirroring across Kubernetes workloads.
  name: Traffic Management
- description: Migrate existing Istio sidecar-based deployments to ambient mode with zero downtime using the free migration tooling.
  name: Istio Migration
- description: Gain full visibility into service-to-service communication with metrics, tracing, and traffic visualization via Kiali and Prometheus.
  name: Kubernetes Observability
- description: Extend ambient mesh policies and security across multiple Kubernetes clusters for hybrid and multi-cloud architectures.
  name: Multi-Cluster Networking
website: https://ambientmesh.io/
---
