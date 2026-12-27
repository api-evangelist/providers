---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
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
artifact_total: 17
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
- group: agent
  href: https://artifacts.apis.io/proxmox/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/proxmox/plans/proxmox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/proxmox-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/proxmox/rules/proxmox-rules.yml
  title: ''
  type: Spectral
  url: rules/proxmox-rules.yml
- group: design
  href: https://artifacts.apis.io/proxmox/vocabulary/proxmox-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/proxmox-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://pve.proxmox.com/wiki/Security_Reporting
- group: design
  href: https://artifacts.apis.io/proxmox/conformance/proxmox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/proxmox-conformance.yml
- group: other
  href: https://artifacts.apis.io/proxmox/overlays/proxmox-access-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/proxmox-access-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/proxmox/well-known/proxmox-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/proxmox-security.txt
- group: auth
  href: https://artifacts.apis.io/proxmox/well-known/proxmox-proxmox-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/proxmox-proxmox-security.txt
- group: agent
  href: https://artifacts.apis.io/proxmox/well-known/proxmox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/proxmox-well-known.yml
- group: other
  href: https://artifacts.apis.io/proxmox/hosts/proxmox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/proxmox-hosts.yml
- group: build
  href: https://artifacts.apis.io/proxmox/integrations/proxmox-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/proxmox-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/proxmox/packages/proxmox-packages.yml
  title: ''
  type: SDKs
  url: packages/proxmox-packages.yml
- group: build
  href: https://artifacts.apis.io/proxmox/packages/proxmox-packages.yml
  title: ''
  type: Packages
  url: packages/proxmox-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://www.proxmox.com/en/services/support-services/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.proxmox.com/en/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://www.proxmox.com/en/products/proxmox-mail-gateway/get-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.proxmox.com/en/about/open-source/developers
- group: other
  href: https://artifacts.apis.io/proxmox/capabilities/proxmox-capability-edges.yml
  title: Proxmox VE Business Capability Map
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
coverage:
  checked: '2026-12-10'
  detail: Documentation pages exist but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://pve.proxmox.com/wiki/Proxmox_VE_API
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-11'
description: Proxmox develops powerful and efficient open-source server solutions, most notably the Proxmox Virtual Environment (Proxmox VE) platform. Proxmox VE combines the KVM hypervisor and LXC containers with software-defined storage, networking, and clustering, delivering a unified web‑managed solution for virtualization, high‑availability, and infrastructure automation. The platform’s REST API, available under /api2/json on port 8006, provides comprehensive access to nodes, clusters, storage, pools, and access management, supporting authentication via API tokens (PVEAPIToken) and ticket‑based sessions. Proxmox also offers complementary products such as Proxmox Backup Server and Proxmox Mail Gateway, emphasizing a broad ecosystem for data protection and mail services.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/proxmox.png
layout: provider
modified: '2026-05-11'
name: Proxmox VE
nav: Providers
network: true
overview: 'Proxmox VE publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Access API, Cluster API, Containers API, and 2 more. Tagged areas include Virtualization, KVM, Containers, LXC, and Clustering.


  The Proxmox VE catalog on APIs.io includes 1 Spectral governance ruleset.


  Proxmox VE''s developer surface includes support, getting-started guide, authentication, documentation, pricing, GitHub presence, and 25 more developer resources.'
plans:
- name: Proxmox VE Plans Pricing
  plan_count: 9
  slug: proxmox-plans-pricing
random_paper: 37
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
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 15.1
      score: 26.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.05
  coverage:
    artifact_dirs: 25
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 53.3
    developer_ergonomics: 55.2
    discoverability: 76.8
    operational_transparency: 14.3
  previous_composite: 46.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
skill_count: 1
skills:
- name: proxmox-access-create-user-and-ticket
  slug: proxmox-access-create-user-and-ticket
  url: https://artifacts.apis.io/proxmox/skills/proxmox-access-create-user-and-ticket.md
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
