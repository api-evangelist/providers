---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Azure Load Balancer Agentic Access
  operation_count: 28
  slug: microsoft-azure-load-balancer-agentic-access
  summary_line: 28 operations · 11 acting
api_count: 1
apis:
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Load Balancers API from Azure Load Balancer — 20 operation(s) for load balancers.
  name: Azure Load Balancer Load Balancers API
  phrasing_intents:
  - id: LoadBalancers_ListAll
    intent: List all load balancers in a subscription
    question: Which load balancers exist across my whole Azure subscription?
  - id: LoadBalancers_SwapPublicIpAddresses
    intent: Swap VIPs between two load balancers
    question: Can I swap the public IP addresses of two load balancers?
  - id: LoadBalancers_List
    intent: List load balancers in a resource group
    question: What load balancers are in one resource group?
  - id: LoadBalancers_Get
    intent: Get a load balancer
    question: How do I view one load balancer's configuration?
  - id: LoadBalancers_CreateOrUpdate
    intent: Create or update a load balancer
    question: How do I create a new load balancer?
  - id: LoadBalancers_UpdateTags
    intent: Update tags on a load balancer
    question: Can I change the tags on a load balancer?
  - id: LoadBalancers_Delete
    intent: Delete a load balancer
    question: How do I delete a load balancer?
  - id: LoadBalancerBackendAddressPools_List
    intent: List backend address pools of a load balancer
    question: Which backend address pools does my load balancer have?
  phrasing_ops: 27
  slug: microsoft-azure-load-balancer-load-balancers-api
artifact_total: 36
collections:
- collection_type: open
  name: Azure Load Balancer REST Load Balancers API
  slug: open-microsoft-azure-load-balancer-load-balancers-api
- collection_type: open
  name: Azure Load Balancer REST Load Balancers Operations API
  slug: open-microsoft-azure-load-balancer-operations-api
- collection_type: open
  name: Azure Load Balancer REST API
  slug: open-microsoft-azure-load-balancer
common:
- group: design
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/rules/microsoft-azure-load-balancer-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-load-balancer-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/json-ld/microsoft-azure-load-balancer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-load-balancer-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/vocabulary/microsoft-azure-load-balancer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-load-balancer-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/data-model/microsoft-azure-load-balancer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-load-balancer-data-model.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/cli/microsoft-azure-load-balancer-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-azure-load-balancer-cli.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/changelog/microsoft-azure-load-balancer-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-azure-load-balancer-changelog.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/conventions/microsoft-azure-load-balancer-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/microsoft-azure-load-balancer-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/conventions/microsoft-azure-load-balancer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-load-balancer-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: operate
  title: ''
  type: Deprecation
  url: https://azure.microsoft.com/updates/azure-basic-load-balancer-will-be-retired-on-30-september-2025-upgrade-to-standard-load-balancer/
- group: design
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/lifecycle/microsoft-azure-load-balancer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-load-balancer-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/errors/microsoft-azure-load-balancer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-load-balancer-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/conformance/microsoft-azure-load-balancer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-load-balancer-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/llms/microsoft-azure-load-balancer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-load-balancer-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/well-known/microsoft-azure-load-balancer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-load-balancer-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/well-known/microsoft-azure-load-balancer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-load-balancer-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/hosts/microsoft-azure-load-balancer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-load-balancer-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/vendors/microsoft-azure-load-balancer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-load-balancer-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/packages/microsoft-azure-load-balancer-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-load-balancer-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/security/microsoft-azure-load-balancer-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-azure-load-balancer-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/security/microsoft-azure-load-balancer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-azure-load-balancer-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/plans/microsoft-azure-load-balancer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-load-balancer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/rate-limits/microsoft-azure-load-balancer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-load-balancer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/finops/microsoft-azure-load-balancer-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-load-balancer-finops.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/capabilities/microsoft-azure-load-balancer-capability-edges.yml
  title: Azure Load Balancer Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-azure-load-balancer-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/agentic-access/microsoft-azure-load-balancer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-load-balancer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/security/microsoft-azure-load-balancer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-load-balancer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/authentication/microsoft-azure-load-balancer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-load-balancer-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/scopes/microsoft-azure-load-balancer-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-load-balancer-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/load-balancer/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/load-balancer/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/
- group: operate
  title: ''
  type: Support
  url: https://azure.microsoft.com/en-us/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://azure.microsoft.com/en-us/support/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: agent
  title: ''
  type: LlmsText
  url: https://portal.azure.com/llms.txt
- group: other
  href: https://artifacts.apis.io/microsoft-azure-load-balancer/compliance/microsoft-azure-load-balancer-compliance.yml
  title: ''
  type: Attestations
  url: compliance/microsoft-azure-load-balancer-compliance.yml
created: '2026-03-13'
description: Azure Load Balancer is a high-performance, low-latency layer-4 load balancing service for distributing inbound and outbound network traffic across virtual machines and other Azure resources. It supports public and internal load balancers, health probes, NAT rules, and HA scenarios.
features:
- description: Distribute TCP and UDP traffic across virtual machines and resources with high performance and low latency.
  name: Layer-4 Load Balancing
- description: Support both public-facing and internal load balancing scenarios for diverse network architectures.
  name: Public and Internal Load Balancers
- description: Monitor backend instance health with configurable TCP, HTTP, and HTTPS probes for automatic failover.
  name: Health Probes
- description: Configure inbound NAT rules to forward traffic to specific backend instances on designated ports.
  name: NAT Rules
- description: Load balance all TCP and UDP flows on all ports simultaneously for network virtual appliance scenarios.
  name: High Availability Ports
- description: Distribute traffic across Azure regions for global high availability and disaster recovery.
  name: Cross-Region Load Balancing
finops:
- has_sources: true
  method: derived
  name: Azure Load Balancer Finops
  primary_unit: ''
  service_category: ''
  slug: microsoft-azure-load-balancer-finops
  template: true
image: https://azure.microsoft.com/svghandler/load-balancer/
integrations:
- description: Distribute network traffic across pools of Azure virtual machines.
  name: Azure Virtual Machines
- description: Integrate with VMSS for automatic scaling and load distribution.
  name: Azure Virtual Machine Scale Sets
- description: Monitor load balancer health, performance metrics, and diagnostic logs.
  name: Azure Monitor
json_schemas:
- name: BackendAddressPool
  property_count: 5
  slug: microsoft-azure-load-balancer-backend-address-pool
- name: FrontendIPConfiguration
  property_count: 6
  slug: microsoft-azure-load-balancer-frontend-ipconfiguration
- name: InboundNatRule
  property_count: 5
  slug: microsoft-azure-load-balancer-inbound-nat-rule
- name: LoadBalancerHealthPerRule
  property_count: 3
  slug: microsoft-azure-load-balancer-load-balancer-health-per-rule
- name: LoadBalancer
  property_count: 9
  slug: microsoft-azure-load-balancer-load-balancer
- name: LoadBalancingRule
  property_count: 5
  slug: microsoft-azure-load-balancer-load-balancing-rule
- name: OperationList
  property_count: 2
  slug: microsoft-azure-load-balancer-operation-list
- name: ResourceList
  property_count: 2
  slug: microsoft-azure-load-balancer-resource-list
- name: Resource
  property_count: 6
  slug: microsoft-azure-load-balancer-resource
jsonld:
- class_count: 5
  name: Microsoft Azure Load Balancer Context
  property_count: 11
  slug: microsoft-azure-load-balancer-context
layout: provider
modified: '2026-05-19'
name: Azure Load Balancer
nav: Providers
network: true
overview: 'Azure Load Balancer publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Load Balancers API. Tagged areas include Microsoft Azure, High Availability, Layer 4, Load Balancing, and Networks.


  The Azure Load Balancer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure Load Balancer''s developer surface includes CLI, changelog, getting-started guide, authentication, developer portal, documentation, pricing, and 38 more developer resources.'
plans:
- name: Azure Load Balancer Plans Pricing
  plan_count: 7
  slug: microsoft-azure-load-balancer-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 6
  name: Azure Load Balancer Rate Limits
  slug: microsoft-azure-load-balancer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Azure Load Balancer API Rules
  rule_count: 58
  severity_counts:
    error: 46
    hint: 0
    info: 5
    warn: 7
  slug: microsoft-azure-load-balancer-rules
scopes:
- name: Azure Load Balancer Scopes
  scope_count: 1
  slug: microsoft-azure-load-balancer-scopes
  summary_line: 1 scope · implicit
score:
  band: exemplar
  composite: 71.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 64.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.98
  coverage:
    artifact_dirs: 40
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 61.5
    developer_ergonomics: 72.1
    discoverability: 85.7
    operational_transparency: 78.6
  previous_composite: 71.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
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
    score: 22.2
screenshot: https://apis.io/screenshots/microsoft-azure-load-balancer/microsoft-azure-load-balancer-2026-06-20T185420.png
security:
- kind: authentication
  name: Azure Load Balancer Authentication
  slug: microsoft-azure-load-balancer-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Azure Load Balancer Domain Security
  slug: microsoft-azure-load-balancer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure Load Balancer Vulnerability Disclosure
  slug: microsoft-azure-load-balancer-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Azure Load Balancer Trust Center
  slug: microsoft-azure-load-balancer-trust-center
  summary_line: GDPR
slug: microsoft-azure-load-balancer
tags:
- Microsoft Azure
- High Availability
- Layer 4
- Load Balancing
- Networks
use_cases:
- description: Distribute traffic across multiple web servers for improved reliability and uptime.
  name: Web Application High Availability
- description: Automatically balance traffic across virtual machine scale sets with auto-scaling capabilities.
  name: VM Scale Set Load Balancing
- description: Distribute traffic across multiple firewall or NVA instances using HA ports.
  name: Network Virtual Appliance Distribution
website: https://www.microsoft.com/
---
