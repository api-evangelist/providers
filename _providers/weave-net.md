---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Weave Net Agentic Access
  operation_count: 13
  slug: weave-net-agentic-access
  summary_line: 13 operations · 9 acting
api_count: 5
apis:
- baseURL: http://127.0.0.1:6784
  baseurl_source: spec
  description: The DNS API from Weave Net — 2 operation(s) for dns.
  name: Weave Net DNS API
  slug: weave-net-dns-api
- baseURL: http://127.0.0.1:6784
  baseurl_source: spec
  description: The IPAM API from Weave Net — 3 operation(s) for ipam.
  name: Weave Net IPAM API
  slug: weave-net-ipam-api
- baseURL: http://127.0.0.1:6784
  baseurl_source: spec
  description: The Network API from Weave Net — 1 operation(s) for network.
  name: Weave Net Network API
  slug: weave-net-network-api
- baseURL: http://127.0.0.1:6784
  baseurl_source: spec
  description: The Peers API from Weave Net — 2 operation(s) for peers.
  name: Weave Net Peers API
  slug: weave-net-peers-api
- baseURL: http://127.0.0.1:6784
  baseurl_source: spec
  description: The Status API from Weave Net — 1 operation(s) for status.
  name: Weave Net Status API
  slug: weave-net-status-api
artifact_total: 50
collections:
- collection_type: open
  name: Weave Net HTTP DNS API
  slug: open-weave-net-dns-api
- collection_type: open
  name: Weave Net HTTP DNS IPAM API
  slug: open-weave-net-ipam-api
- collection_type: open
  name: Weave Net HTTP DNS Network API
  slug: open-weave-net-network-api
- collection_type: open
  name: Weave Net HTTP DNS Peers API
  slug: open-weave-net-peers-api
- collection_type: open
  name: Weave Net HTTP DNS Status API
  slug: open-weave-net-status-api
- collection_type: open
  name: Weave Net HTTP API
  slug: open-weave-net
common:
- group: commercial
  href: https://artifacts.apis.io/weave-net/plans/weave-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/weave-net-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/weave-net/rate-limits/weave-net-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/weave-net-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/weave-net/finops/weave-net-finops.yml
  title: ''
  type: FinOps
  url: finops/weave-net-finops.yml
- group: agent
  href: https://artifacts.apis.io/weave-net/agentic-access/weave-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/weave-net-agentic-access.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/weaveworks
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/weaveworks/weave
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/weaveworks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://github.com/weaveworks/weave/blob/master/LICENSE
- group: auth
  title: ''
  type: Security
  url: https://github.com/weaveworks/weave/blob/master/SECURITY.md
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/weaveworks/weave/blob/master/CHANGELOG.md
- group: operate
  title: ''
  type: Support
  url: https://github.com/weaveworks/weave/issues
- group: design
  href: https://artifacts.apis.io/weave-net/rules/weave-net-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/weave-net-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/weave-net/vocabulary/weave-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/weave-net-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/weave-net/terms/weave-net-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/weave-net-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/weave-net/eligibility/weave-net-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/weave-net-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/weave-net/data-license/weave-net-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/weave-net-data-license.yml
created: '2026-03-26'
description: Weave Net is an open source container networking plugin that creates a virtual network connecting Docker containers and Kubernetes pods across multiple hosts. It provides automatic IP address management (IPAM), DNS resolution via WeaveDNS, network policy enforcement, and optional encryption for container-to-container communication. The Weave Net daemon exposes a local HTTP API on port 6784 for programmatic network management. Weave Net is maintained by Weaveworks and is archived but remains widely used in production environments.
examples:
- key_count: 2
  name: Weave Net Connect Request Example
  slug: weave-net-connect-request-example
- key_count: 3
  name: Weave Net Connection Info Example
  slug: weave-net-connection-info-example
- key_count: 2
  name: Weave Net Dns Status Example
  slug: weave-net-dns-status-example
- key_count: 4
  name: Weave Net Ipam Status Example
  slug: weave-net-ipam-status-example
- key_count: 3
  name: Weave Net Peer Info Example
  slug: weave-net-peer-info-example
- key_count: 3
  name: Weave Net Router Status Example
  slug: weave-net-router-status-example
- key_count: 1
  name: Weave Net Status Response Example
  slug: weave-net-status-response-example
features:
- description: Creates a virtual network connecting containers across multiple hosts without requiring any configuration of the physical network.
  name: Container Overlay Network
- description: Automatically allocates IP addresses to containers from a configurable subnet using distributed consensus.
  name: Automatic IPAM
- description: Built-in DNS resolution for containers by hostname, making services discoverable by name on the Weave network.
  name: WeaveDNS
- description: Optional encryption of all network traffic using NaCl for secure container-to-container communication.
  name: Network Encryption
- description: Native Kubernetes CNI plugin for pod-to-pod networking across nodes.
  name: Kubernetes Integration
- description: Docker network plugin for seamless multi-host Docker container networking.
  name: Docker Integration
- description: Kernel-level packet forwarding using Open vSwitch for high-performance networking.
  name: Fast Datapath
finops:
- has_sources: false
  method: generated
  name: Weave Net Finops
  primary_unit: request
  service_category: API
  slug: weave-net-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/weave-net.png
json_schemas:
- name: ConnectRequest
  property_count: 2
  slug: weave-net-connect-request
- name: ConnectionInfo
  property_count: 3
  slug: weave-net-connection-info
- name: DNSStatus
  property_count: 2
  slug: weave-net-dns-status
- name: IPAMStatus
  property_count: 4
  slug: weave-net-ipam-status
- name: PeerInfo
  property_count: 3
  slug: weave-net-peer-info
- name: RouterStatus
  property_count: 3
  slug: weave-net-router-status
- name: StatusResponse
  property_count: 4
  slug: weave-net-status-response
json_structures:
- name: Weave Net Connect Request Structure
  property_count: 2
  slug: weave-net-connect-request-structure
- name: Weave Net Connection Info Structure
  property_count: 3
  slug: weave-net-connection-info-structure
- name: Weave Net Dns Status Structure
  property_count: 2
  slug: weave-net-dns-status-structure
- name: Weave Net Ipam Status Structure
  property_count: 4
  slug: weave-net-ipam-status-structure
- name: Weave Net Peer Info Structure
  property_count: 3
  slug: weave-net-peer-info-structure
- name: Weave Net Router Status Structure
  property_count: 3
  slug: weave-net-router-status-structure
- name: Weave Net Status Response Structure
  property_count: 4
  slug: weave-net-status-response-structure
jsonld:
- class_count: 8
  name: Weave Net Context
  property_count: 19
  slug: weave-net-context
layout: provider
modified: '2026-05-19'
name: Weave Net
nav: Providers
network: true
overview: 'Weave Net is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including DNS API, IPAM API, Network API, and 2 more. Tagged areas include Containers, Networking, Kubernetes, Docker, and IPAM.


  The Weave Net catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Weave Net''s developer surface includes changelog, support, and 14 more developer resources.'
plans:
- name: Weave Net Plans Pricing
  plan_count: 3
  slug: weave-net-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: Weave Net Rate Limits
  slug: weave-net-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Weave Net — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: weave-net-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Weave Net API Rules
  rule_count: 27
  severity_counts:
    error: 8
    hint: 0
    info: 6
    warn: 13
  slug: weave-net-spectral-rules
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.19
  coverage:
    artifact_dirs: 17
    catalog_earned: 61.0
    catalog_earned_first_party: 0.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 27.3
    contract_quality: 23.7
    developer_ergonomics: 20.9
    discoverability: 62.5
    operational_transparency: 35.7
  previous_composite: 28.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 6
      marker_coverage: 100.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/weave-net/weave-net-2026-06-20T201316.png
slug: weave-net
tags:
- Containers
- Networking
- Kubernetes
- Docker
- IPAM
- Open Source
- CNCF
use_cases:
- description: Connect Docker containers across multiple physical or virtual machines without complex network configuration.
  name: Multi-Host Docker Networking
- description: Provide pod-to-pod networking for Kubernetes clusters as a CNI-compliant network plugin.
  name: Kubernetes Pod Networking
- description: Automate container IP allocation and release in orchestration workflows.
  name: Automated IP Management
- description: Enable container service discovery by DNS name using WeaveDNS.
  name: Service Discovery
---
