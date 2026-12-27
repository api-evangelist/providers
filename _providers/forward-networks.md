---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 117
  human_in_the_loop: 2
  name: Forward Networks Agentic Access
  operation_count: 189
  slug: forward-networks-agentic-access
  summary_line: 189 operations · 117 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://fwd.app/api
  baseurl_source: declared
  description: Define groups of network infrastructure elements or packet header values
  name: Forward Networks Aliases API
  slug: forward-networks-aliases-api
- baseURL: https://fwd.app/api
  baseurl_source: declared
  description: Enable or define automated checks that verify network policy and behavior
  name: Forward Networks Checks API
  slug: forward-networks-checks-api
- baseURL: https://fwd.app/api
  baseurl_source: declared
  description: Specify the network devices to collect from and model
  name: Forward Networks Classic Devices API
  slug: forward-networks-classic-devices-api
- baseURL: https://fwd.app/api
  baseurl_source: declared
  description: Provide network device credentials needed for network collection
  name: Forward Networks Credentials API
  slug: forward-networks-credentials-api
- baseURL: https://fwd.app/api
  baseurl_source: declared
  description: Get current API version information
  name: Forward Networks Current Version API
  slug: forward-networks-current-version-api
- baseURL: https://fwd.app/api
  baseurl_source: declared
  description: List or manage tags associated with network devices and endpoints
  name: Forward Networks Device Tags API
  slug: forward-networks-device-tags-api
- baseURL: https://fwd.app/api
  baseurl_source: declared
  description: Configure jump servers to assist in reaching network devices
  name: Forward Networks Jump Servers API
  slug: forward-networks-jump-servers-api
- baseURL: https://fwd.app/api
  baseurl_source: declared
  description: Configure configuration and state collection from network devices
  name: Forward Networks Network Collection API
  slug: forward-networks-network-collection-api
- baseURL: https://fwd.app/api
  baseurl_source: declared
  description: List the modeled network devices
  name: Forward Networks Network Devices API
  slug: forward-networks-network-devices-api
- baseURL: https://fwd.app/api
  baseurl_source: declared
  description: Configure network endpoint profiles and specify the network endpoints to collect from
  name: Forward Networks Network Endpoints API
  slug: forward-networks-network-endpoints-api
- baseURL: https://fwd.app/api
  baseurl_source: declared
  description: Get, create, update, or delete a network's user-defined locations
  name: Forward Networks Network Locations API
  slug: forward-networks-network-locations-api
- baseURL: https://fwd.app/api
  baseurl_source: declared
  description: List or manage the network Snapshots collected from network devices
  name: Forward Networks Network Snapshots API
  slug: forward-networks-network-snapshots-api
- baseURL: https://fwd.app/api
  baseurl_source: declared
  description: List the links inferred between network devices and override them if necessary
  name: Forward Networks Network Topology API
  slug: forward-networks-network-topology-api
- baseURL: https://fwd.app/api
  baseurl_source: declared
  description: Create, list, rename, or delete model networks
  name: Forward Networks API
  slug: forward-networks-networks-api
- baseURL: https://fwd.app/api
  baseurl_source: declared
  description: Ask the Network Query Engine for structured, vendor-agnostic network information
  name: Forward Networks NQE API
  slug: forward-networks-nqe-api
- baseURL: https://fwd.app/api
  baseurl_source: declared
  description: Trace packets through the network model
  name: Forward Networks Path Search API
  slug: forward-networks-path-search-api
- baseURL: https://fwd.app/api
  baseurl_source: declared
  description: Model a network’s internet connections, intranets, L2VPNs, L3VPNs, WAN circuits, and encryptors
  name: Forward Networks Synthetic Devices API
  slug: forward-networks-synthetic-devices-api
- baseURL: https://fwd.app/api
  baseurl_source: declared
  description: Administer the system, including database backups
  name: Forward Networks System Administration API
  slug: forward-networks-system-administration-api
- baseURL: https://fwd.app/api
  baseurl_source: declared
  description: Manage user accounts
  name: Forward Networks User Accounts API
  slug: forward-networks-user-accounts-api
- baseURL: https://fwd.app/api
  baseurl_source: declared
  description: Identify network devices potentially impacted by CVEs
  name: Forward Networks Vulnerability Analysis API
  slug: forward-networks-vulnerability-analysis-api
artifact_total: 52
collections:
- collection_type: open
  name: 'Forward Networks: Complete Aliases API'
  slug: open-forward-networks-aliases-api
- collection_type: open
  name: 'Forward Networks: Complete Aliases Checks API'
  slug: open-forward-networks-checks-api
- collection_type: open
  name: 'Forward Networks: Complete Aliases Classic Devices API'
  slug: open-forward-networks-classic-devices-api
- collection_type: open
  name: 'Forward Networks: Complete Aliases Credentials API'
  slug: open-forward-networks-credentials-api
- collection_type: open
  name: 'Forward Networks: Complete Aliases Current Version API'
  slug: open-forward-networks-current-version-api
- collection_type: open
  name: 'Forward Networks: Complete Aliases Device Tags API'
  slug: open-forward-networks-device-tags-api
- collection_type: open
  name: 'Forward Networks: Complete Aliases Jump Servers API'
  slug: open-forward-networks-jump-servers-api
- collection_type: open
  name: 'Forward Networks: Complete Aliases Network Collection API'
  slug: open-forward-networks-network-collection-api
- collection_type: open
  name: 'Forward Networks: Complete Aliases Network Devices API'
  slug: open-forward-networks-network-devices-api
- collection_type: open
  name: 'Forward Networks: Complete Aliases Network Endpoints API'
  slug: open-forward-networks-network-endpoints-api
- collection_type: open
  name: 'Forward Networks: Complete Aliases Network Locations API'
  slug: open-forward-networks-network-locations-api
- collection_type: open
  name: 'Forward Networks: Complete Aliases Network Snapshots API'
  slug: open-forward-networks-network-snapshots-api
- collection_type: open
  name: 'Forward Networks: Complete Aliases Network Topology API'
  slug: open-forward-networks-network-topology-api
- collection_type: open
  name: 'Forward : Complete Aliases Networks API'
  slug: open-forward-networks-networks-api
- collection_type: open
  name: 'Forward Networks: Complete Aliases NQE API'
  slug: open-forward-networks-nqe-api
- collection_type: open
  name: 'Forward Networks: Complete Aliases Path Search API'
  slug: open-forward-networks-path-search-api
- collection_type: open
  name: 'Forward Networks: Complete Aliases Synthetic Devices API'
  slug: open-forward-networks-synthetic-devices-api
- collection_type: open
  name: 'Forward Networks: Complete Aliases System Administration API'
  slug: open-forward-networks-system-administration-api
- collection_type: open
  name: 'Forward Networks: Complete Aliases User Accounts API'
  slug: open-forward-networks-user-accounts-api
- collection_type: open
  name: 'Forward Networks: Complete Aliases Vulnerability Analysis API'
  slug: open-forward-networks-vulnerability-analysis-api
common:
- group: commercial
  href: https://artifacts.apis.io/forward-networks/plans/forward-networks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/forward-networks-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.forwardnetworks.com/feed/
- group: other
  href: https://artifacts.apis.io/forward-networks/capabilities/forward-networks-capability-edges.yml
  title: Forward Networks Business Capability Map
  type: CapabilityMap
  url: capabilities/forward-networks-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.fwd.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fwd.app/
- group: agent
  href: https://artifacts.apis.io/forward-networks/mcp/forward-networks-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/forward-networks-mcp.yml
- group: build
  href: https://artifacts.apis.io/forward-networks/packages/forward-networks-packages.yml
  title: ''
  type: Packages
  url: packages/forward-networks-packages.yml
- group: build
  href: https://artifacts.apis.io/forward-networks/packages/forward-networks-packages.yml
  title: ''
  type: SDKs
  url: packages/forward-networks-packages.yml
- group: agent
  href: https://artifacts.apis.io/forward-networks/llms/forward-networks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/forward-networks-llms.txt
- group: other
  href: https://artifacts.apis.io/forward-networks/overlays/forward-networks-complete-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/forward-networks-complete-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/forward-networks/authentication/forward-networks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/forward-networks-authentication.yml
- group: design
  href: https://artifacts.apis.io/forward-networks/conventions/forward-networks-conventions.yml
  title: ''
  type: Conventions
  url: conventions/forward-networks-conventions.yml
- group: design
  href: https://artifacts.apis.io/forward-networks/errors/forward-networks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/forward-networks-problem-types.yml
- group: design
  href: https://artifacts.apis.io/forward-networks/lifecycle/forward-networks-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/forward-networks-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/forward-networks/data-model/forward-networks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/forward-networks-data-model.yml
- group: design
  href: https://artifacts.apis.io/forward-networks/conformance/forward-networks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/forward-networks-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.forwardnetworks.com/compliance/
- group: agent
  href: https://artifacts.apis.io/forward-networks/agentic-access/forward-networks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/forward-networks-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/forward-networks/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/forward-networks/well-known/forward-networks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/forward-networks-well-known.yml
- group: auth
  href: https://artifacts.apis.io/forward-networks/well-known/forward-networks-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/forward-networks-security.txt
- group: auth
  href: https://artifacts.apis.io/forward-networks/security/forward-networks-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/forward-networks-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/forward-networks/security/forward-networks-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/forward-networks-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.forwardnetworks.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/forward-networks/security/forward-networks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forward-networks-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.forwardnetworks.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forwardnetworks
- group: commercial
  title: ''
  type: Pricing
  url: https://www.forwardnetworks.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://fwd.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.forwardnetworks.com/master-services-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.forwardnetworks.com/privacy-policy/
- group: company
  title: ''
  type: Website
  url: https://www.forwardnetworks.com/
- group: other
  href: https://artifacts.apis.io/forward-networks/privacy/forward-networks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/forward-networks-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/forwardnetworks/forward-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/forwardnetworks/forward-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/forwardnetworks/forward-netbox
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/forwardnetworks/fwdctl
created: '2026-07-17'
description: Forward Networks builds network digital-twin software (Forward Enterprise) that creates a mathematically accurate, vendor-agnostic model of large hybrid and multi-cloud networks. Networking, security, cloud, and compliance teams use it to verify network behavior before and after changes, trace packet paths, run automated policy checks, analyze CVE/vulnerability exposure, and query the network as structured data through the Network Query Engine (NQE). The Forward Enterprise Complete API is an OpenAPI 3.2.0 surface of 189 operations across 108 paths — covering Networks, Snapshots, Checks, Path Search, NQE, Vulnerability Analysis, and system administration — secured with HTTP Basic authentication and complemented by a Go client, a Terraform provider, and an open-source MCP server.
finops:
- has_sources: true
  method: derived
  name: Forward Networks Finops
  primary_unit: ''
  service_category: ''
  slug: forward-networks-finops
  template: true
image: https://www.forwardnetworks.com/wp-content/uploads/2026/04/header-logo.svg
layout: provider
mcp_servers:
- description: Open-source MCP server (Go, stdio transport) published in the Forward Networks GitHub org. Exposes 54 tools plus 6 workflow prompts and a network-context resource, validated against the official Forwa
  name: Forward Networks MCP Server
  slug: forward-mcp
modified: '2026-10-06'
name: Forward Networks
nav: Providers
network: true
overview: 'Forward Networks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Aliases API, Checks API, Classic Devices API, and 17 more. Tagged areas include Company, Networks, Network Automation, Network Digital Twin, and Network Security.


  The Forward Networks catalog on APIs.io includes 1 Spectral governance ruleset.


  Forward Networks'' developer surface includes documentation, authentication, engineering blog, pricing, signup flow, and 32 more developer resources.'
plans:
- name: Forward Networks Plans Pricing
  plan_count: 0
  slug: forward-networks-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Forward Networks API Rules
  rule_count: 57
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 9
  slug: forward-networks-rules
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 41.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.83
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 56.9
    developer_ergonomics: 39.0
    discoverability: 71.7
    operational_transparency: 9.5
  previous_composite: 46.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/forward-networks/forward-networks-2026-07-25T215024.png
security:
- kind: authentication
  name: Forward Networks Authentication
  slug: forward-networks-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Forward Networks Domain Security
  slug: forward-networks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Forward Networks Vulnerability Disclosure
  slug: forward-networks-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Forward Networks Trust Center
  slug: forward-networks-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, FedRAMP, GDPR
skill_count: 3
skills:
- name: Trace a packet path through the network
  slug: forward-networks-path-search
  url: https://artifacts.apis.io/forward-networks/skills/forward-networks-path-search.md
- name: Run a Network Query Engine (NQE) query
  slug: forward-networks-run-nqe-query
  url: https://artifacts.apis.io/forward-networks/skills/forward-networks-run-nqe-query.md
- name: Collect a snapshot and run network checks
  slug: forward-networks-snapshot-and-check
  url: https://artifacts.apis.io/forward-networks/skills/forward-networks-snapshot-and-check.md
slug: forward-networks
tags:
- Company
- Networks
- Network Automation
- Network Digital Twin
- Network Security
- Network Verification
- Path Analysis
- Vulnerability Management
- NQE
- Compliance
website: https://www.forwardnetworks.com/
---
