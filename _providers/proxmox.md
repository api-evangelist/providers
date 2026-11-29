---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Proxmox VE Agentic Access
  operation_count: 8
  slug: proxmox-agentic-access
  summary_line: 8 operations · 5 acting
api_count: 1
apis:
- description: 'REST-style management API for Proxmox VE covering nodes, virtual machines, containers, storage, networking, clustering, pools, and access management. Authenticated via API tokens (PVEAPIToken header) '
  name: Proxmox VE API
  slug: ve-api
- baseURL: https://your.server:8006/api2/json
  baseurl_source: declared
  description: The Access API from Proxmox VE — 3 operation(s) for access.
  name: Proxmox VE Access API
  phrasing_intents:
  - id: postAccessTicket
    intent: Log in and get an authentication ticket
    question: How do I get a session ticket to call the Proxmox API?
  - id: getAccessUsers
    intent: List configured users
    question: Which users are configured on the Proxmox cluster?
  - id: postAccessUsers
    intent: Create a new user
    question: How do I add a new user to Proxmox?
  - id: deleteAccessUsersByUserid
    intent: Delete a user
    question: How do I remove a user from the cluster?
  phrasing_ops: 4
  slug: proxmox-access-api
- baseURL: https://your.server:8006/api2/json
  baseurl_source: declared
  description: The Cluster API from Proxmox VE — 1 operation(s) for cluster.
  name: Proxmox VE Cluster API
  phrasing_intents:
  - id: getVersion
    intent: Get the Proxmox VE API version
    question: Which version of the Proxmox VE API is this node running?
  phrasing_ops: 1
  slug: proxmox-cluster-api
- baseURL: https://your.server:8006/api2/json
  baseurl_source: declared
  description: The Containers API from Proxmox VE — 2 operation(s) for containers.
  name: Proxmox VE Containers API
  phrasing_intents:
  - id: postNodesByNodeLxc
    intent: Create an LXC container
    question: How do I create a new LXC container on a Proxmox node?
  - id: postNodesByNodeLxcByVmidStatusStart
    intent: Start an LXC container
    question: How do I start an LXC container that is stopped?
  phrasing_ops: 2
  slug: proxmox-containers-api
- baseURL: https://your.server:8006/api2/json
  baseurl_source: declared
  description: The Nodes API from Proxmox VE — 1 operation(s) for nodes.
  name: Proxmox VE Nodes API
  phrasing_intents:
  - id: getNodesByNodeStatus
    intent: Get a node's runtime status
    question: How do I check the CPU, memory and network load of a Proxmox node?
  phrasing_ops: 1
  slug: proxmox-nodes-api
artifact_total: 15
collections:
- collection_type: open
  name: Proxmox VE Access API
  slug: open-proxmox-access-api
- collection_type: open
  name: Proxmox VE Access Cluster API
  slug: open-proxmox-cluster-api
- collection_type: open
  name: Proxmox VE Access Containers API
  slug: open-proxmox-containers-api
- collection_type: open
  name: Proxmox VE Access Nodes API
  slug: open-proxmox-nodes-api
- collection_type: open
  name: Proxmox VE API
  slug: open-proxmox
common:
- group: other
  href: https://artifacts.apis.io/proxmox/capabilities/proxmox-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/proxmox-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/proxmox/agentic-access/proxmox-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/proxmox-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/proxmox/security/proxmox-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/proxmox-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/proxmox/security/proxmox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proxmox-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/proxmox/authentication/proxmox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/proxmox-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/proxmox
- group: company
  title: ''
  type: Website
  url: https://www.proxmox.com
- group: docs
  title: ''
  type: Documentation
  url: https://pve.proxmox.com/pve-docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.proxmox.com/en/proxmox-virtual-environment/pricing
- group: other
  title: ''
  type: Download
  url: https://www.proxmox.com/en/downloads
- group: other
  title: ''
  type: API Viewer
  url: https://pve.proxmox.com/pve-docs/api-viewer/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/proxmox
- group: operate
  title: ''
  type: Community Forum
  url: https://forum.proxmox.com
created: '2026-05-11'
description: Proxmox Virtual Environment (Proxmox VE) is an open-source server virtualization platform that combines KVM hypervisor and LXC containers, software-defined storage and networking, and clustering and high- availability features in a single web-managed solution. The Proxmox VE API exposes all platform operations under /api2/json on port 8006, including node, cluster, storage, pool, and access management endpoints. Supported authentication methods include stateless API tokens (PVEAPIToken header) and ticket-based sessions issued via /access/ticket.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/proxmox.png
layout: provider
modified: '2026-05-11'
name: Proxmox VE
nav: Providers
network: true
overview: 'Proxmox VE publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Access API, Cluster API, Containers API, and 2 more. Tagged areas include Virtualization, KVM, Containers, LXC, and Clustering.


  The Proxmox VE catalog on APIs.io includes 1 Spectral governance ruleset.


  Proxmox VE''s developer surface includes authentication, documentation, pricing, GitHub presence, and 9 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Proxmox VE API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: proxmox-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.25
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 13.6
    contract_quality: 50.0
    developer_ergonomics: 21.4
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 28.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/proxmox/proxmox-2026-06-20T192222.png
security:
- kind: authentication
  name: Proxmox VE Authentication
  slug: proxmox-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Proxmox VE Domain Security
  slug: proxmox-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Proxmox VE Vulnerability Disclosure
  slug: proxmox-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: proxmox
tags:
- Virtualization
- KVM
- Containers
- LXC
- Clustering
- Open Source
website: https://www.proxmox.com
---
