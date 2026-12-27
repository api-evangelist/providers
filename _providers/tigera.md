---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Goldmane is the Calico flow aggregation and network-observability service introduced in Calico Open Source 3.30. It exposes a gRPC API for querying aggregated flow data — List for point-in-time querie
  name: Goldmane Flows API
  slug: goldmane-flows-api
- description: 'A remote Model Context Protocol server published on the tigera.io host, advertised through RFC 8414 OAuth authorization-server metadata and RFC 9728 protected-resource metadata. The server fronts the '
  name: Tigera MCP Server
  slug: tigera-mcp-server
- description: A read-only REST API on the Calico Cloud SaaS management plane that returns the same vCPU usage and managed-cluster data shown on the Usage Metrics page, for capacity planning, FinOps and license-comp
  name: Calico Cloud Usage API
  slug: calico-cloud-usage-api
- baseURL: https://kubernetes.default.svc/apis/projectcalico.org/v3
  baseurl_source: declared
  description: The projectcalicoOrg API from Tigera — 1 operation(s) for projectcalicoorg.
  name: Tigera Projectcalico Org API
  phrasing_intents:
  - id: getProjectcalicoOrgAPIGroup
    intent: Get the projectcalico.org API group
    question: What does the projectcalico.org API group contain?
  phrasing_ops: 1
  slug: tigera-projectcalicoorg-api
- baseURL: https://kubernetes.default.svc/apis/projectcalico.org/v3
  baseurl_source: declared
  description: The projectcalicoOrg_v3 API from Tigera — 121 operation(s) for projectcalicoorg_v3.
  name: Tigera Projectcalico Org V3 API
  slug: tigera-projectcalicoorg-v3-api
- baseURL: https://kubernetes.default.svc/apis/projectcalico.org/v3
  baseurl_source: declared
  description: The version API from Tigera — 1 operation(s) for version.
  name: Tigera Version API
  phrasing_intents:
  - id: getCodeVersion
    intent: Get the code version
    question: Which version of the code is running?
  phrasing_ops: 1
  slug: tigera-version-api
- baseURL: https://goldmane.calico-system.svc:7443
  baseurl_source: declared
  description: The apis API from Tigera — 1 operation(s) for apis.
  name: Tigera APIS API
  phrasing_intents:
  - id: getAPIVersions
    intent: List the API versions available
    question: Which versions of the API server's APIs are available?
  phrasing_ops: 1
  slug: tigera-apis-api
artifact_total: 24
asyncapis:
- description: ''
  name: Tigera Calico Cloud Webhooks
  slug: tigera-calico-cloud-webhooks
collections:
- collection_type: open
  name: Generic API Server APIS API
  slug: open-tigera-apis-api
- collection_type: open
  name: Generic API Server Projectcalico Org API
  slug: open-tigera-projectcalicoorg-api
- collection_type: open
  name: Generic API Server Projectcalico Org V3 API
  slug: open-tigera-projectcalicoorg-v3-api
- collection_type: open
  name: Generic API Server Version API
  slug: open-tigera-version-api
common:
- group: other
  href: https://artifacts.apis.io/tigera/capabilities/tigera-capability-edges.yml
  title: Tigera Business Capability Map
  type: CapabilityMap
  url: capabilities/tigera-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/tigera/plans/tigera-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tigera-plans-pricing.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/projectcalico/calico/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/projectcalico/calico/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/projectcalico/calico/blob/master/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/projectcalico/calico/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/projectcalico/calico/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.tigera.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tigera.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tigera.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tigera.io/calico-cloud/reference/rest-api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tigera.io/calico/latest/getting-started/kubernetes/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.tigera.io/calico-support/
- group: operate
  title: ''
  type: Community
  url: https://www.tigera.io/project-calico/community/
- group: company
  title: ''
  type: Blog
  url: https://www.tigera.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tigera
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/projectcalico/calico
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tigera.io/tigera-products/calico-cloud-pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.calicocloud.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tigera.io/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tigera.io/legal/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://www.tigera.io/contact/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.calicocloud.io/
- group: auth
  title: ''
  type: Security
  url: https://www.tigera.io/vulnerability-disclosure/
- group: auth
  title: ''
  type: SecurityBulletins
  url: https://www.tigera.io/security-bulletins/
- group: auth
  title: ''
  type: Compliance
  url: https://www.tigera.io/tigera-products/calico-cloud-trust-center/
- group: auth
  href: https://artifacts.apis.io/tigera/security/tigera-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tigera-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tigera/security/tigera-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tigera-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tigera/security/tigera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tigera-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tigera/authentication/tigera-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tigera-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tigera/scopes/tigera-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tigera-scopes.yml
- group: agent
  href: https://artifacts.apis.io/tigera/well-known/tigera-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tigera-well-known.yml
- group: agent
  href: https://artifacts.apis.io/tigera/llms/tigera-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tigera-llms.txt
- group: agent
  href: https://artifacts.apis.io/tigera/mcp/tigera-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tigera-mcp.yml
- group: build
  href: https://artifacts.apis.io/tigera/mcp/tigera-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tigera-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/tigera/packages/tigera-packages.yml
  title: ''
  type: Packages
  url: packages/tigera-packages.yml
- group: build
  href: https://artifacts.apis.io/tigera/packages/tigera-packages.yml
  title: ''
  type: SDKs
  url: packages/tigera-packages.yml
- group: build
  href: https://artifacts.apis.io/tigera/cli/tigera-cli.yml
  title: ''
  type: CLI
  url: cli/tigera-cli.yml
- group: design
  href: https://artifacts.apis.io/tigera/conventions/tigera-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tigera-conventions.yml
- group: design
  href: https://artifacts.apis.io/tigera/conventions/tigera-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tigera-conventions.yml
- group: design
  href: https://artifacts.apis.io/tigera/conformance/tigera-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tigera-conformance.yml
- group: design
  href: https://artifacts.apis.io/tigera/errors/tigera-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tigera-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tigera/lifecycle/tigera-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tigera-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/tigera/changelog/tigera-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tigera-changelog.yml
- group: design
  href: https://artifacts.apis.io/tigera/data-model/tigera-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tigera-data-model.yml
- group: design
  href: https://artifacts.apis.io/tigera/asyncapi/tigera-calico-cloud-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tigera-calico-cloud-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/tigera/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/tigera/overlays/tigera-calico-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tigera-calico-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tigera/grpc/tigera-goldmane-api.proto
  title: ''
  type: Protobuf
  url: grpc/tigera-goldmane-api.proto
- group: commercial
  href: https://artifacts.apis.io/tigera/terms/tigera-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tigera-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tigera/privacy/tigera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tigera-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tigera/compliance/tigera-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tigera-compliance.yml
- group: other
  href: https://artifacts.apis.io/tigera/eligibility/tigera-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tigera-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tigera/data-license/tigera-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tigera-data-license.yml
created: '2026-08-05'
description: 'Tigera is the creator of Project Calico, the open-source networking and network-security engine for Kubernetes, and the company behind Calico Open Source, Calico Enterprise and Calico Cloud. Its products deliver container networking (BGP, eBPF, VPP and standard Linux data planes), tiered network policy and microsegmentation, egress gateways and egress access control, cluster mesh, an Envoy-based ingress gateway, workload-based IDS/IPS/WAF and threat detection, and full-stack observability (Service Graph, flow/DNS/L7 logs, packet capture) for Kubernetes clusters. The programmable surface is Kubernetes-native: the projectcalico.org/v3 aggregated API server exposes 27 custom resources through a published Swagger 2.0 definition, the Goldmane gRPC service exposes aggregated flow observability, calicoctl and kubectl are the first-party CLIs, and Calico Cloud adds a SaaS management plane with a read-only Usage API and security-event webhooks.'
finops:
- has_sources: true
  method: derived
  name: Tigera Finops
  primary_unit: vcpu hour
  service_category: ''
  slug: tigera-finops
  template: false
image: https://www.tigera.io/app/uploads/2026/01/generic-Tigera-1200x628-1.png
layout: provider
mcp_servers:
- description: Tigera publishes a remote Model Context Protocol server on its primary marketing host. It was not found in any MCP registry or in the Tigera documentation — it was discovered by probing /.well-known/*
  name: Tigera MCP Server
  slug: tigera
modified: '2026-08-05'
name: Tigera
nav: Providers
network: true
overview: 'Tigera publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Projectcalico Org API, Projectcalico Org V3 API, Version API, and 4 more. Tagged areas include Company, Kubernetes, Networking, Network Security, and Container Security.


  The Tigera catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Tigera''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 47 more developer resources.'
plans:
- name: Tigera Plans Pricing
  plan_count: 2
  slug: tigera-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Tigera API Rules
  rule_count: 39
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 6
  slug: tigera-rules
scopes:
- name: Tigera Scopes
  scope_count: 1
  slug: tigera-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 63.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: base
      contribution: 2.86
      facet: open_source
      score: 85.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.13
  coverage:
    artifact_dirs: 40
    catalog_earned: 47.5
    catalog_earned_first_party: 8.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 45.7
    developer_ergonomics: 73.8
    discoverability: 66.7
    operational_transparency: 42.9
  open_source:
    applies: true
    score: 85.0
  previous_composite: 63.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: site-plugin
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tigera/tigera-2026-08-17T082354.png
security:
- kind: authentication
  name: Tigera Authentication
  slug: tigera-authentication
  summary_line: http/apiKey/oauth2/openIdConnect/mutualTLS · 6 schemes
- kind: domain-security
  name: Tigera Domain Security
  slug: tigera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tigera Vulnerability Disclosure
  slug: tigera-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Tigera Trust Center
  slug: tigera-trust-center
  summary_line: CSA STAR, SOC 2, PCI DSS, GDPR, CCPA
skill_count: 3
skills:
- name: Audit a cluster's Calico policy posture
  slug: tigera-audit-cluster-policy-posture
  url: https://artifacts.apis.io/tigera/skills/tigera-audit-cluster-policy-posture.md
- name: Capture pod traffic to troubleshoot a Calico policy
  slug: tigera-capture-and-troubleshoot-traffic
  url: https://artifacts.apis.io/tigera/skills/tigera-capture-and-troubleshoot-traffic.md
- name: Stage and promote a Calico network policy
  slug: tigera-stage-and-promote-network-policy
  url: https://artifacts.apis.io/tigera/skills/tigera-stage-and-promote-network-policy.md
slug: tigera
tags:
- Company
- Kubernetes
- Networking
- Network Security
- Container Security
- Cloud-Native
- Observability
- Microsegmentation
- Zero Trust
- eBPF
- Open Source
website: https://www.tigera.io/
---
