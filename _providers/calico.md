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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: false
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
  score: 44.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Calico Agentic Access
  operation_count: 28
  slug: calico-agentic-access
  summary_line: 28 operations · 14 acting
api_count: 1
apis:
- description: 'The Calico Client Library provides programmatic access to manage Calico resources such as network policies, IP pools, BGP configuration, host and workload endpoints, and IPAM settings. It is the core '
  name: Calico Client API
  slug: calico-client-api
- description: calicoctl is the command-line tool that enables operators and automation systems to create, read, update, and delete Calico resources such as policies, IP pools, BGP peers, host endpoints, and workloa
  name: calicoctl CLI
  slug: calicoctl-cli
- description: Calico exposes its networking and security primitives through Kubernetes Custom Resource Definitions (CRDs) including NetworkPolicy, GlobalNetworkPolicy, IPPool, BGPConfiguration, BGPPeer, HostEndpoin
  name: Calico Kubernetes CRDs
  slug: calico-kubernetes-crds
- baseURL: https://{kube_apiserver_host}/apis/projectcalico.org/v3
  baseurl_source: declared
  description: The BGPConfiguration API from Calico — 2 operation(s) for bgpconfiguration.
  name: Calico BGPConfiguration API
  phrasing_intents:
  - id: listBGPConfiguration
    intent: List BGP configurations
    question: What BGP configurations are set on my Calico cluster?
  - id: readBGPConfiguration
    intent: Get a BGP configuration
    question: How do I read one BGP configuration by name?
  phrasing_ops: 2
  slug: calico-bgpconfiguration-api
- baseURL: https://{kube_apiserver_host}/apis/projectcalico.org/v3
  baseurl_source: declared
  description: The BGPPeer API from Calico — 2 operation(s) for bgppeer.
  name: Calico BGPPeer API
  phrasing_intents:
  - id: listBGPPeer
    intent: List BGP peers
    question: Which BGP peers are configured on my Calico cluster?
  - id: createBGPPeer
    intent: Create a BGP peer
    question: How do I peer Calico with a router over BGP?
  - id: readBGPPeer
    intent: Get a BGP peer
    question: What remote address and AS number does one BGP peer use?
  - id: replaceBGPPeer
    intent: Replace a BGP peer
    question: How do I change the remote address of an existing BGP peer?
  - id: deleteBGPPeer
    intent: Delete a BGP peer
    question: How do I stop Calico from peering with a router?
  phrasing_ops: 5
  slug: calico-bgppeer-api
- baseURL: https://{kube_apiserver_host}/apis/projectcalico.org/v3
  baseurl_source: declared
  description: The GlobalNetworkPolicy API from Calico — 2 operation(s) for globalnetworkpolicy.
  name: Calico GlobalNetworkPolicy API
  phrasing_intents:
  - id: listGlobalNetworkPolicy
    intent: List global network policies
    question: Which global network policies are defined across the cluster?
  - id: createGlobalNetworkPolicy
    intent: Create a global network policy
    question: How do I define a cluster-wide network policy that applies to all nodes?
  - id: readGlobalNetworkPolicy
    intent: Get a global network policy
    question: What rules does a specific global network policy contain?
  - id: replaceGlobalNetworkPolicy
    intent: Replace a global network policy
    question: How do I overwrite an existing global network policy with a new spec?
  - id: deleteGlobalNetworkPolicy
    intent: Delete a global network policy
    question: How do I remove a global network policy from the cluster?
  phrasing_ops: 5
  slug: calico-globalnetworkpolicy-api
- baseURL: https://{kube_apiserver_host}/apis/projectcalico.org/v3
  baseurl_source: declared
  description: The HostEndpoint API from Calico — 2 operation(s) for hostendpoint.
  name: Calico HostEndpoint API
  phrasing_intents:
  - id: listHostEndpoint
    intent: List host endpoints
    question: Which host endpoints are registered on my Calico nodes?
  - id: createHostEndpoint
    intent: Create a host endpoint
    question: How do I register a new host endpoint on a node?
  - id: readHostEndpoint
    intent: Get a host endpoint
    question: What IP and name does a specific host endpoint have?
  - id: deleteHostEndpoint
    intent: Delete a host endpoint
    question: How do I remove a host endpoint from a node?
  phrasing_ops: 4
  slug: calico-hostendpoint-api
- baseURL: https://{kube_apiserver_host}/apis/projectcalico.org/v3
  baseurl_source: declared
  description: The Profile API from Calico — 2 operation(s) for profile.
  name: Calico Profile API
  phrasing_intents:
  - id: listProfile
    intent: List network profiles
    question: What network profiles are defined in Calico?
  - id: readProfile
    intent: Get a network profile
    question: How do I view one network profile's rules?
  phrasing_ops: 2
  slug: calico-profile-api
- baseURL: https://{kube_apiserver_host}/apis/projectcalico.org/v3
  baseurl_source: declared
  description: The IP Pool API from Calico — 2 operation(s) for ip pool.
  name: Calico IP Pool API
  phrasing_intents:
  - id: listIPPool
    intent: List IP pools
    question: Which IP pools are configured in Calico?
  - id: createIPPool
    intent: Create an IP pool
    question: How do I add a new IP pool for pod addresses?
  - id: readIPPool
    intent: Get an IP pool
    question: What CIDR and tier does a specific IP pool have?
  - id: replaceIPPool
    intent: Replace an IP pool
    question: How do I change the CIDR of an existing IP pool?
  - id: deleteIPPool
    intent: Delete an IP pool
    question: How do I remove an IP pool?
  phrasing_ops: 5
  slug: calico-ip-pool-api
- baseURL: https://{kube_apiserver_host}/apis/projectcalico.org/v3
  baseurl_source: declared
  description: The Network Policy API from Calico — 2 operation(s) for network policy.
  name: Calico Network Policy API
  phrasing_intents:
  - id: listNamespacedNetworkPolicy
    intent: List Calico network policies in a namespace
    question: Which Calico network policies are defined in a namespace?
  - id: createNamespacedNetworkPolicy
    intent: Create a network policy
    question: How do I restrict traffic to a namespace with a network policy?
  - id: readNamespacedNetworkPolicy
    intent: Get a Calico network policy
    question: What rules does a specific Calico network policy contain?
  - id: replaceNamespacedNetworkPolicy
    intent: Replace a Calico network policy
    question: How do I overwrite a Calico network policy with a new spec?
  - id: deleteNamespacedNetworkPolicy
    intent: Delete a Calico network policy
    question: How do I delete a Calico network policy from a namespace?
  phrasing_ops: 5
  slug: calico-network-policy-api
artifact_total: 32
collections:
- collection_type: open
  name: Project Calico API (projectcalico.org/v3) BGPConfiguration API
  slug: open-calico-bgpconfiguration-api
- collection_type: open
  name: Project Calico API (projectcalico.org/v3) BGPConfiguration BGPPeer API
  slug: open-calico-bgppeer-api
- collection_type: open
  name: Project Calico API (projectcalico.org/v3) BGPConfiguration GlobalNetworkPolicy API
  slug: open-calico-globalnetworkpolicy-api
- collection_type: open
  name: Project Calico API (projectcalico.org/v3) BGPConfiguration HostEndpoint API
  slug: open-calico-hostendpoint-api
- collection_type: open
  name: Project Calico API (projectcalico.org/v3) BGPConfiguration IPPool API
  slug: open-calico-ippool-api
- collection_type: open
  name: Project Calico API (projectcalico.org/v3) BGPConfiguration NetworkPolicy API
  slug: open-calico-networkpolicy-api
- collection_type: open
  name: Project Calico API (projectcalico.org/v3) BGPConfiguration Profile API
  slug: open-calico-profile-api
- collection_type: open
  name: Project Calico API (projectcalico.org/v3)
  slug: open-calico
common:
- group: other
  href: https://artifacts.apis.io/calico/capabilities/calico-capability-edges.yml
  title: Calico Business Capability Map
  type: CapabilityMap
  url: capabilities/calico-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/calico/overlays/calico-ippool-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/calico-ippool-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/calico/overlays/calico-networkpolicy-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/calico-networkpolicy-api-overlay.yaml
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
  url: https://github.com/projectcalico/calico/blob/master/LICENSE.md
- group: agent
  href: https://artifacts.apis.io/calico/agentic-access/calico-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/calico-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/calico/security/calico-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/calico-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/calico/security/calico-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calico-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/calico/authentication/calico-authentication.yml
  title: ''
  type: Authentication
  url: authentication/calico-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tigera/
- group: company
  title: ''
  type: Website
  url: https://www.tigera.io/project-calico/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tigera.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tigera.io/calico/latest/getting-started/kubernetes/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/projectcalico
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/projectcalico/calico
- group: company
  title: ''
  type: Blog
  url: https://www.tigera.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tigera.io/tigera-products/calico/
- group: operate
  title: ''
  type: Slack
  url: https://slack.projectcalico.org/
- group: learn
  title: ''
  type: Training
  url: https://www.tigera.io/interactive-training/
- group: auth
  title: ''
  type: Certification
  url: https://www.tigera.io/lp/calico-certification/
- group: build
  title: ''
  type: Integrations
  url: https://www.tigera.io/partners/
- group: build
  href: https://artifacts.apis.io/calico/packages/calico-packages.yml
  title: ''
  type: Packages
  url: packages/calico-packages.yml
- group: build
  href: https://artifacts.apis.io/calico/packages/calico-packages.yml
  title: ''
  type: SDKs
  url: packages/calico-packages.yml
- group: build
  href: https://artifacts.apis.io/calico/cli/calico-cli.yml
  title: ''
  type: CLI
  url: cli/calico-cli.yml
- group: agent
  href: https://artifacts.apis.io/calico/mcp/calico-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/calico-mcp.yml
- group: build
  href: https://artifacts.apis.io/calico/mcp/calico-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/calico-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/calico/llms/calico-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/calico-llms.txt
- group: agent
  href: https://artifacts.apis.io/calico/well-known/calico-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/calico-well-known.yml
- group: other
  href: https://artifacts.apis.io/calico/grpc/calico-goldmane-api.proto
  title: ''
  type: Protobuf
  url: grpc/calico-goldmane-api.proto
- group: other
  href: https://artifacts.apis.io/calico/grpc/_index.yml
  title: ''
  type: Protobuf
  url: grpc/_index.yml
- group: docs
  href: https://artifacts.apis.io/calico/json-schema/_index.yml
  title: ''
  type: JSONSchema
  url: json-schema/_index.yml
- group: design
  href: https://artifacts.apis.io/calico/conformance/calico-conformance.yml
  title: ''
  type: Conformance
  url: conformance/calico-conformance.yml
- group: auth
  href: https://artifacts.apis.io/calico/conformance/calico-conformance.yml
  title: ''
  type: Compliance
  url: conformance/calico-conformance.yml
- group: auth
  href: https://artifacts.apis.io/calico/security/calico-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/calico-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/calico/security/calico-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/calico-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/calico/errors/calico-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/calico-problem-types.yml
- group: design
  href: https://artifacts.apis.io/calico/lifecycle/calico-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/calico-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.calicocloud.io/
- group: operate
  href: https://artifacts.apis.io/calico/lifecycle/calico-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/calico-lifecycle.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.tigera.io/calico/latest/release-notes/
- group: operate
  href: https://artifacts.apis.io/calico/changelog/calico-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/calico-changelog.yml
- group: auth
  href: https://artifacts.apis.io/calico/scopes/calico-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/calico-scopes.yml
- group: design
  href: https://artifacts.apis.io/calico/conventions/calico-conventions.yml
  title: ''
  type: Conventions
  url: conventions/calico-conventions.yml
- group: design
  href: https://artifacts.apis.io/calico/conventions/calico-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/calico-conventions.yml
- group: design
  href: https://artifacts.apis.io/calico/data-model/calico-data-model.yml
  title: ''
  type: DataModel
  url: data-model/calico-data-model.yml
- group: start
  href: https://artifacts.apis.io/calico/sandbox/calico-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/calico-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/calico/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/calico/plans/calico-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/calico-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/calico/rate-limits/calico-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/calico-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/calico/finops/calico-finops.yml
  title: ''
  type: FinOps
  url: finops/calico-finops.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tigera.io/calico/latest/reference/
- group: operate
  title: ''
  type: Support
  url: https://www.tigera.io/calico-support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://github.com/projectcalico/calico/discussions
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tigera.io/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tigera.io/legal/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://www.calicocloud.io/login
- group: commercial
  href: https://artifacts.apis.io/calico/terms/calico-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/calico-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/calico/privacy/calico-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/calico-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/calico/compliance/calico-compliance.yml
  title: ''
  type: Attestations
  url: compliance/calico-compliance.yml
- group: other
  href: https://artifacts.apis.io/calico/eligibility/calico-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/calico-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/calico/data-license/calico-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/calico-data-license.yml
created: '2026-03-26'
description: Calico is an open source networking and network security solution for containers, virtual machines, and native host-based workloads. Created and maintained by Tigera, it is the most widely adopted solution for container networking and security, powering over 8 million nodes daily across 166 countries.
finops:
- has_sources: true
  method: derived
  name: Calico Finops
  primary_unit: ''
  service_category: ''
  slug: calico-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/calico.png
layout: provider
mcp_servers:
- description: A live, OAuth-protected remote MCP server operated by Tigera, Inc. — the company that creates and maintains Project Calico — on www.tigera.io, the host that also serves Calico's Website, Blog and Pric
  name: Tigera MCP Server
  slug: tigera-mcp-server
modified: '2026-09-05'
name: Calico
nav: Providers
network: true
overview: 'Calico publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including BGPConfiguration API, BGPPeer API, GlobalNetworkPolicy API, and 7 more. Tagged areas include CNI, Containers, eBPF, Kubernetes, and Network Policy.


  The Calico catalog on APIs.io includes 1 Spectral governance ruleset.


  Calico''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, training material, CLI, and 57 more developer resources.'
plans:
- name: Calico Plans Pricing
  plan_count: 3
  slug: calico-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Calico Rate Limits
  slug: calico-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Calico API Rules
  rule_count: 52
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 2
  slug: calico-rules
scopes:
- name: Calico Scopes
  scope_count: 1
  slug: calico-scopes
  summary_line: 1 scope · authorization_code
score:
  band: exemplar
  composite: 68.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: base
      contribution: 2.22
      facet: open_source
      score: 85.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.93
  coverage:
    artifact_dirs: 43
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 53.2
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 42.9
  open_source:
    applies: true
    score: 85.0
  previous_composite: 68.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
screenshot: https://apis.io/screenshots/calico/calico-2026-06-20T173846.png
security:
- kind: authentication
  name: Calico Authentication
  slug: calico-authentication
  summary_line: http/mutualTLS · 2 schemes
- kind: domain-security
  name: Calico Domain Security
  slug: calico-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Calico Vulnerability Disclosure
  slug: calico-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Calico Trust Center
  slug: calico-trust-center
  summary_line: SOC 2, Cloud Security Alliance (CSA), GDPR, CCPA, PCI DSS
skill_count: 3
skills:
- name: calico-host-endpoint-protection
  slug: calico-host-endpoint-protection
  url: https://artifacts.apis.io/calico/skills/calico-host-endpoint-protection.md
- name: calico-ip-pool-and-bgp
  slug: calico-ip-pool-and-bgp
  url: https://artifacts.apis.io/calico/skills/calico-ip-pool-and-bgp.md
- name: calico-namespace-default-deny
  slug: calico-namespace-default-deny
  url: https://artifacts.apis.io/calico/skills/calico-namespace-default-deny.md
slug: calico
tags:
- CNI
- Containers
- eBPF
- Kubernetes
- Network Policy
- Network Security
- Networking
- Open Source
- Service Mesh
website: https://www.tigera.io/project-calico/
---
