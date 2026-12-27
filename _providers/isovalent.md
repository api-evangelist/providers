---
access_model:
  confidence: medium
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - authentication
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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Isovalent Agentic Access
  operation_count: 47
  slug: isovalent-agentic-access
  summary_line: 47 operations · 14 acting
api_count: 2
apis:
- description: The gRPC Hubble Observer, Relay, and Peer APIs that stream real-time network flow, service-map, and connectivity observability events from Cilium's eBPF dataplane.
  name: Hubble Observer API
  slug: hubble-observer-api
- baseURL: unix:///var/run/cilium/cilium.sock
  baseurl_source: declared
  description: The bgp API from Isovalent — 3 operation(s) for bgp.
  name: Isovalent Bgp API
  slug: isovalent-bgp-api
- baseURL: unix:///var/run/cilium/cilium.sock
  baseurl_source: declared
  description: The connectivity API from Isovalent — 2 operation(s) for connectivity.
  name: Isovalent Connectivity API
  slug: isovalent-connectivity-api
- baseURL: unix:///var/run/cilium/cilium.sock
  baseurl_source: declared
  description: The daemon API from Isovalent — 9 operation(s) for daemon.
  name: Isovalent Daemon API
  slug: isovalent-daemon-api
- baseURL: unix:///var/run/cilium/cilium.sock
  baseurl_source: declared
  description: The endpoint API from Isovalent — 6 operation(s) for endpoint.
  name: Isovalent Endpoint API
  slug: isovalent-endpoint-api
- baseURL: unix:///var/run/cilium/cilium.sock
  baseurl_source: declared
  description: The Healthz API from Isovalent — 1 operation(s) for healthz.
  name: Isovalent Healthz API
  slug: isovalent-healthz-api
- baseURL: unix:///var/run/cilium/cilium.sock
  baseurl_source: declared
  description: The ipam API from Isovalent — 2 operation(s) for ipam.
  name: Isovalent Ipam API
  slug: isovalent-ipam-api
- baseURL: unix:///var/run/cilium/cilium.sock
  baseurl_source: declared
  description: The policy API from Isovalent — 10 operation(s) for policy.
  name: Isovalent Policy API
  slug: isovalent-policy-api
- baseURL: unix:///var/run/cilium/cilium.sock
  baseurl_source: declared
  description: The prefilter API from Isovalent — 1 operation(s) for prefilter.
  name: Isovalent Prefilter API
  slug: isovalent-prefilter-api
- baseURL: unix:///var/run/cilium/cilium.sock
  baseurl_source: declared
  description: The service API from Isovalent — 2 operation(s) for service.
  name: Isovalent Service API
  slug: isovalent-service-api
artifact_total: 57
collections:
- collection_type: open
  name: Cilium bgp API
  slug: open-isovalent-bgp-api
- collection_type: open
  name: Cilium bgp connectivity API
  slug: open-isovalent-connectivity-api
- collection_type: open
  name: Cilium bgp daemon API
  slug: open-isovalent-daemon-api
- collection_type: open
  name: Cilium bgp endpoint API
  slug: open-isovalent-endpoint-api
- collection_type: open
  name: Cilium bgp Healthz API
  slug: open-isovalent-healthz-api
- collection_type: open
  name: Cilium bgp ipam API
  slug: open-isovalent-ipam-api
- collection_type: open
  name: Cilium bgp policy API
  slug: open-isovalent-policy-api
- collection_type: open
  name: Cilium bgp prefilter API
  slug: open-isovalent-prefilter-api
- collection_type: open
  name: Cilium bgp service API
  slug: open-isovalent-service-api
common:
- group: design
  href: https://artifacts.apis.io/isovalent/rules/isovalent-rules.yml
  title: ''
  type: Spectral
  url: rules/isovalent-rules.yml
- group: design
  href: https://artifacts.apis.io/isovalent/json-ld/isovalent-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/isovalent-context.jsonld
- group: design
  href: https://artifacts.apis.io/isovalent/vocabulary/isovalent-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/isovalent-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/isovalent/hosts/isovalent-hosts.yml
  title: ''
  type: Hosts
  url: hosts/isovalent-hosts.yml
- group: build
  href: https://artifacts.apis.io/isovalent/integrations/isovalent-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/isovalent-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/isovalent/vendors/isovalent-vendors.yml
  title: ''
  type: Vendors
  url: vendors/isovalent-vendors.yml
- group: other
  href: https://artifacts.apis.io/isovalent/capabilities/isovalent-capability-edges.yml
  title: Isovalent Business Capability Map
  type: CapabilityMap
  url: capabilities/isovalent-capability-edges.yml
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: auth
  href: https://artifacts.apis.io/isovalent/security/isovalent-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/isovalent-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/isovalent/security/isovalent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/isovalent-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/isovalent/agentic-access/isovalent-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/isovalent-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/isovalent/security/isovalent-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/isovalent-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/isovalent/packages/isovalent-packages.yml
  title: ''
  type: Packages
  url: packages/isovalent-packages.yml
- group: build
  href: https://artifacts.apis.io/isovalent/packages/isovalent-packages.yml
  title: ''
  type: SDKs
  url: packages/isovalent-packages.yml
- group: build
  href: https://artifacts.apis.io/isovalent/cli/isovalent-cli.yml
  title: ''
  type: CLI
  url: cli/isovalent-cli.yml
- group: auth
  href: https://artifacts.apis.io/isovalent/authentication/isovalent-authentication.yml
  title: ''
  type: Authentication
  url: authentication/isovalent-authentication.yml
- group: design
  href: https://artifacts.apis.io/isovalent/conventions/isovalent-conventions.yml
  title: ''
  type: Conventions
  url: conventions/isovalent-conventions.yml
- group: design
  href: https://artifacts.apis.io/isovalent/errors/isovalent-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/isovalent-problem-types.yml
- group: design
  href: https://artifacts.apis.io/isovalent/lifecycle/isovalent-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/isovalent-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/isovalent/lifecycle/isovalent-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/isovalent-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/isovalent/conformance/isovalent-conformance.yml
  title: ''
  type: Conformance
  url: conformance/isovalent-conformance.yml
- group: design
  href: https://artifacts.apis.io/isovalent/data-model/isovalent-data-model.yml
  title: ''
  type: DataModel
  url: data-model/isovalent-data-model.yml
- group: operate
  href: https://artifacts.apis.io/isovalent/changelog/isovalent-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/isovalent-changelog.yml
- group: start
  href: https://artifacts.apis.io/isovalent/sandbox/isovalent-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/isovalent-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/isovalent/mcp/isovalent-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/isovalent-mcp.yml
- group: agent
  href: https://artifacts.apis.io/isovalent/llms/isovalent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/isovalent-llms.txt
- group: other
  href: https://artifacts.apis.io/isovalent/overlays/isovalent-cilium-agent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/isovalent-cilium-agent-overlay.yaml
- group: other
  href: https://artifacts.apis.io/isovalent/overlays/isovalent-cilium-health-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/isovalent-cilium-health-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/isovalent/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/isovalent/grpc/isovalent-hubble-observer.proto
  title: ''
  type: Protobuf
  url: grpc/isovalent-hubble-observer.proto
- group: company
  title: ''
  type: Website
  url: https://isovalent.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cilium.io/en/stable/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cilium.io/en/stable/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cilium.io/en/stable/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cilium.io/en/stable/gettingstarted/
- group: company
  title: ''
  type: Blog
  url: https://isovalent.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://isovalent.com/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cilium
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.cilium.io/en/stable/community/roadmap/
- group: operate
  title: ''
  type: Community
  url: https://cilium.io/get-involved/
- group: commercial
  title: ''
  type: Pricing
  url: https://isovalent.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://isovalent.com/privacy-policy/
created: '2026-07-17'
description: Isovalent is the company founded in 2017 by the creators of Cilium, the eBPF-based networking, security, and observability platform for Kubernetes and cloud-native infrastructure. Isovalent builds and maintains the open source Cilium project (a CNCF graduated project), the Hubble observability layer, and the Tetragon runtime security engine, and offers commercial Isovalent Enterprise for Cilium and Isovalent Enterprise for Tetragon distributions with hardened builds, support, and advanced features. Cilium replaces kube-proxy and traditional CNI plugins with identity-aware, eBPF-powered dataplane networking, network policy, service mesh, multi-cluster mesh, and deep flow-level observability. The developer surface spans the JSON REST API served by the cilium-agent, the cilium-health connectivity API, the gRPC Hubble Observer/Relay flow APIs, first-party Go client packages, and the cilium and hubble command-line tools. Isovalent was acquired by Cisco in 2024 and its technology
  now underpins Cisco's cloud-native security portfolio.
finops:
- has_sources: true
  method: derived
  name: Isovalent Finops
  primary_unit: ''
  service_category: ''
  slug: isovalent-finops
  template: true
image: https://isovalent.com/favicon.ico
json_schemas:
- name: BgpPeer
  property_count: 18
  slug: isovalent-bgp-peer
- name: BgpRoutePolicy
  property_count: 4
  slug: isovalent-bgp-route-policy
- name: BgpRoute
  property_count: 4
  slug: isovalent-bgp-route
- name: ClusterNodeStatus
  property_count: 4
  slug: isovalent-cluster-node-status
- name: DaemonConfiguration
  property_count: 2
  slug: isovalent-daemon-configuration
- name: DaemonConfigurationSpec
  property_count: 2
  slug: isovalent-daemon-configuration-spec
- name: DebugInfo
  property_count: 11
  slug: isovalent-debug-info
- name: DNSLookup
  property_count: 7
  slug: isovalent-dnslookup
- name: EndpointConfigurationSpec
  property_count: 2
  slug: isovalent-endpoint-configuration-spec
- name: EndpointConfigurationStatus
  property_count: 3
  slug: isovalent-endpoint-configuration-status
- name: EndpointHealth
  property_count: 4
  slug: isovalent-endpoint-health
- name: Endpoint
  property_count: 3
  slug: isovalent-endpoint
- name: HealthResponse
  property_count: 3
  slug: isovalent-health-response
- name: HealthStatusResponse
  property_count: 4
  slug: isovalent-health-status-response
- name: IdentityEndpoints
  property_count: 2
  slug: isovalent-identity-endpoints
- name: Identity
  property_count: 3
  slug: isovalent-identity
- name: IPAMResponse
  property_count: 4
  slug: isovalent-ipamresponse
- name: IPListEntry
  property_count: 5
  slug: isovalent-iplist-entry
- name: LabelConfiguration
  property_count: 2
  slug: isovalent-label-configuration
- name: LabelConfigurationSpec
  property_count: 1
  slug: isovalent-label-configuration-spec
- name: LRPSpec
  property_count: 7
  slug: isovalent-lrpspec
- name: NameManager
  property_count: 2
  slug: isovalent-name-manager
- name: NodeID
  property_count: 2
  slug: isovalent-node-id
- name: Policy
  property_count: 2
  slug: isovalent-policy
- name: Prefilter
  property_count: 2
  slug: isovalent-prefilter
- name: Service
  property_count: 2
  slug: isovalent-service
- name: StatusResponse
  property_count: 31
  slug: isovalent-status-response
jsonld:
- class_count: 120
  name: Isovalent Context
  property_count: 353
  slug: isovalent-context
layout: provider
modified: '2026-08-19'
name: Isovalent
nav: Providers
network: true
overview: 'Isovalent publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Bgp API, Connectivity API, Daemon API, and 7 more. Tagged areas include Company, Networking, Kubernetes, eBPF, and Security.


  The Isovalent catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Isovalent''s developer surface includes CLI, authentication, changelog, sandbox, documentation, API reference, getting-started guide, and 35 more developer resources.'
plans:
- name: Isovalent Plans Pricing
  plan_count: 0
  slug: isovalent-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Isovalent Rate Limits
  slug: isovalent-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Isovalent API Rules
  rule_count: 41
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 6
  slug: isovalent-rules
score:
  band: developing
  composite: 49.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.52
  coverage:
    artifact_dirs: 44
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 54.5
    developer_ergonomics: 80.8
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 49.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/isovalent/isovalent-2026-07-25T222948.png
security:
- kind: authentication
  name: Isovalent Authentication
  slug: isovalent-authentication
  summary_line: none-local-socket/mutualTLS · 2 schemes
- kind: domain-security
  name: Isovalent Domain Security
  slug: isovalent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Isovalent Vulnerability Disclosure
  slug: isovalent-vulnerability-disclosure
  summary_line: contact published
skill_count: 2
skills:
- name: inspect-cilium-endpoints-and-identities
  slug: isovalent-inspect-endpoints-and-identities
  url: https://artifacts.apis.io/isovalent/skills/isovalent-inspect-endpoints-and-identities.md
- name: Observe network flows with Hubble
  slug: isovalent-observe-network-flows-with-hubble
  url: https://artifacts.apis.io/isovalent/skills/isovalent-observe-network-flows-with-hubble.md
slug: isovalent
tags:
- Company
- Networking
- Kubernetes
- eBPF
- Security
- Observability
- Cloud-Native
- Service Mesh
- CNI
- Container Networking
website: https://isovalent.com/
---
