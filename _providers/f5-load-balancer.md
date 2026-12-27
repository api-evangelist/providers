---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: F5 Load Balancer Agentic Access
  operation_count: 53
  slug: f5-load-balancer-agentic-access
  summary_line: 53 operations · 19 acting
api_count: 3
apis:
- baseURL: https://bigip-host/mgmt/tm
  baseurl_source: declared
  description: Retrieve the original device configuration before Declarative Onboarding modifications were applied.
  name: F5 Load Balancer Config API
  slug: f5-load-balancer-config-api
- baseURL: https://bigip-host/mgmt/tm
  baseurl_source: declared
  description: Manage internal and external data groups used for address, string, and integer lookups in traffic processing decisions.
  name: F5 Load Balancer Data Groups API
  slug: f5-load-balancer-data-groups-api
- baseURL: https://bigip-host/mgmt/tm
  baseurl_source: declared
  description: Submit, retrieve, and manage AS3 declarations that describe the desired application services configuration state on the BIG-IP system.
  name: F5 Load Balancer Declarations API
  slug: f5-load-balancer-declarations-api
- baseURL: https://bigip-host/mgmt/tm
  baseurl_source: declared
  description: Retrieve version and capability information about the installed AS3 extension.
  name: F5 Load Balancer Info API
  slug: f5-load-balancer-info-api
- baseURL: https://bigip-host/mgmt/tm
  baseurl_source: declared
  description: Inspect the current state of BIG-IP configuration classes known to Declarative Onboarding.
  name: F5 Load Balancer Inspect API
  slug: f5-load-balancer-inspect-api
- baseURL: https://bigip-host/mgmt/tm
  baseurl_source: declared
  description: Manage iRules for custom traffic management logic using the F5 Tcl-based scripting language.
  name: F5 Load Balancer iRules API
  slug: f5-load-balancer-irules-api
- baseURL: https://bigip-host/mgmt/tm
  baseurl_source: declared
  description: Configure health monitors that verify the availability and performance of nodes, pool members, and services.
  name: F5 Load Balancer Monitors API
  slug: f5-load-balancer-monitors-api
- baseURL: https://bigip-host/mgmt/tm
  baseurl_source: declared
  description: Manage backend server nodes identified by IP address or FQDN that serve as the foundation for pool member definitions.
  name: F5 Load Balancer Nodes API
  slug: f5-load-balancer-nodes-api
- baseURL: https://bigip-host/mgmt/tm
  baseurl_source: declared
  description: Manage local traffic policies that provide rule-based traffic steering and content manipulation capabilities.
  name: F5 Load Balancer Policies API
  slug: f5-load-balancer-policies-api
- baseURL: https://bigip-host/mgmt/tm
  baseurl_source: declared
  description: Manage individual server members within load balancing pools including their state, ratio, priority group, and connection limits.
  name: F5 Load Balancer Pool Members API
  slug: f5-load-balancer-pool-members-api
- baseURL: https://bigip-host/mgmt/tm
  baseurl_source: declared
  description: Manage pools of backend servers for load distribution and health monitoring.
  name: F5 Load Balancer Pools API
  slug: f5-load-balancer-pools-api
- baseURL: https://bigip-host/mgmt/tm
  baseurl_source: declared
  description: Manage traffic profiles that define how the BIG-IP processes different types of network traffic including HTTP, TCP, SSL, and persistence.
  name: F5 Load Balancer Profiles API
  slug: f5-load-balancer-profiles-api
- baseURL: https://bigip-host/mgmt/tm
  baseurl_source: declared
  description: Manage SNAT (Secure Network Address Translation) pools that define translation addresses for outbound connections.
  name: F5 Load Balancer SNAT Pools API
  slug: f5-load-balancer-snat-pools-api
- baseURL: https://bigip-host/mgmt/tm
  baseurl_source: declared
  description: Manage SSL certificates and keys used for TLS/SSL termination and re-encryption on virtual servers.
  name: F5 Load Balancer SSL Certificates API
  slug: f5-load-balancer-ssl-certificates-api
- baseURL: https://bigip-host/mgmt/tm
  baseurl_source: declared
  description: Access system-level information and configuration including device status, software versions, and global settings.
  name: F5 Load Balancer System API
  slug: f5-load-balancer-system-api
- baseURL: https://bigip-host/mgmt/tm
  baseurl_source: declared
  description: Monitor the status of asynchronous declaration processing tasks.
  name: F5 Load Balancer Tasks API
  slug: f5-load-balancer-tasks-api
- baseURL: https://bigip-host/mgmt/tm
  baseurl_source: declared
  description: Manage virtual servers that direct client traffic to appropriate server pools based on configured rules and profiles.
  name: F5 Load Balancer Virtual Servers API
  slug: f5-load-balancer-virtual-servers-api
artifact_total: 45
collections:
- collection_type: open
  name: F5 Load Balancer F5 BIG-IP Application Services 3 Extension (AS3) API
  slug: open-f5-load-balancer-as3
- collection_type: open
  name: F5 Load Balancer F5 BIG-IP Application Services 3 Extension (AS3) Config API
  slug: open-f5-load-balancer-config-api
- collection_type: open
  name: F5 Load Balancer F5 BIG-IP Application Services 3 Extension (AS3) Config Data Groups API
  slug: open-f5-load-balancer-data-groups-api
- collection_type: open
  name: F5 Load Balancer F5 BIG-IP Application Services 3 Extension (AS3) Config Declarations API
  slug: open-f5-load-balancer-declarations-api
- collection_type: open
  name: F5 Load Balancer F5 BIG-IP Declarative Onboarding (DO) API
  slug: open-f5-load-balancer-declarative-onboarding
- collection_type: open
  name: F5 Load Balancer F5 BIG-IP iControl REST API
  slug: open-f5-load-balancer-icontrol-rest
- collection_type: open
  name: F5 Load Balancer F5 BIG-IP Application Services 3 Extension (AS3) Config Info API
  slug: open-f5-load-balancer-info-api
- collection_type: open
  name: F5 Load Balancer F5 BIG-IP Application Services 3 Extension (AS3) Config Inspect API
  slug: open-f5-load-balancer-inspect-api
- collection_type: open
  name: F5 Load Balancer F5 BIG-IP Application Services 3 Extension (AS3) Config iRules API
  slug: open-f5-load-balancer-irules-api
- collection_type: open
  name: F5 Load Balancer F5 BIG-IP Application Services 3 Extension (AS3) Config Monitors API
  slug: open-f5-load-balancer-monitors-api
- collection_type: open
  name: F5 Load Balancer F5 BIG-IP Application Services 3 Extension (AS3) Config Nodes API
  slug: open-f5-load-balancer-nodes-api
- collection_type: open
  name: F5 Load Balancer F5 BIG-IP Application Services 3 Extension (AS3) Config Policies API
  slug: open-f5-load-balancer-policies-api
- collection_type: open
  name: F5 Load Balancer F5 BIG-IP Application Services 3 Extension (AS3) Config Pool Members API
  slug: open-f5-load-balancer-pool-members-api
- collection_type: open
  name: F5 Load Balancer F5 BIG-IP Application Services 3 Extension (AS3) Config Pools API
  slug: open-f5-load-balancer-pools-api
- collection_type: open
  name: F5 Load Balancer F5 BIG-IP Application Services 3 Extension (AS3) Config Profiles API
  slug: open-f5-load-balancer-profiles-api
- collection_type: open
  name: F5 Load Balancer F5 BIG-IP Application Services 3 Extension (AS3) Config SNAT Pools API
  slug: open-f5-load-balancer-snat-pools-api
- collection_type: open
  name: F5 Load Balancer F5 BIG-IP Application Services 3 Extension (AS3) Config SSL Certificates API
  slug: open-f5-load-balancer-ssl-certificates-api
- collection_type: open
  name: F5 Load Balancer F5 BIG-IP Application Services 3 Extension (AS3) Config System API
  slug: open-f5-load-balancer-system-api
- collection_type: open
  name: F5 Load Balancer F5 BIG-IP Application Services 3 Extension (AS3) Config Tasks API
  slug: open-f5-load-balancer-tasks-api
- collection_type: open
  name: F5 Load Balancer F5 BIG-IP Application Services 3 Extension (AS3) Config Virtual Servers API
  slug: open-f5-load-balancer-virtual-servers-api
common:
- group: commercial
  href: https://artifacts.apis.io/f5-load-balancer/plans/f5-load-balancer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/f5-load-balancer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/f5-load-balancer/rate-limits/f5-load-balancer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/f5-load-balancer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/f5-load-balancer/finops/f5-load-balancer-finops.yml
  title: ''
  type: FinOps
  url: finops/f5-load-balancer-finops.yml
- group: other
  href: https://artifacts.apis.io/f5-load-balancer/capabilities/f5-load-balancer-capability-edges.yml
  title: F5 Load Balancer Business Capability Map
  type: CapabilityMap
  url: capabilities/f5-load-balancer-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/f5-load-balancer/agentic-access/f5-load-balancer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/f5-load-balancer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/f5-load-balancer/security/f5-load-balancer-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/f5-load-balancer-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/f5-load-balancer/security/f5-load-balancer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/f5-load-balancer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/f5-load-balancer/authentication/f5-load-balancer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/f5-load-balancer-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://clouddocs.f5.com/
- group: docs
  title: ''
  type: Documentation
  url: https://clouddocs.f5.com/api/
- group: operate
  title: ''
  type: Support
  url: https://www.f5.com/services/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.f5.com/company/policies/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.f5.com/company/policies/privacy-notice
- group: company
  title: ''
  type: Blog
  url: https://www.f5.com/company/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/F5Networks
- group: company
  title: ''
  type: Website
  url: https://www.f5.com
- group: commercial
  href: https://artifacts.apis.io/f5-load-balancer/terms/f5-load-balancer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/f5-load-balancer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/f5-load-balancer/privacy/f5-load-balancer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/f5-load-balancer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/f5-load-balancer/compliance/f5-load-balancer-compliance.yml
  title: ''
  type: Attestations
  url: compliance/f5-load-balancer-compliance.yml
- group: other
  href: https://artifacts.apis.io/f5-load-balancer/eligibility/f5-load-balancer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/f5-load-balancer-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/f5-load-balancer/ai-preferences/f5-load-balancer-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/f5-load-balancer-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/f5-load-balancer/data-license/f5-load-balancer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/f5-load-balancer-data-license.yml
created: '2024-01-01'
description: APIs for managing F5 BIG-IP Load Balancer configuration, monitoring, and operations. F5 BIG-IP is an application delivery controller that provides intelligent traffic management, load balancing, and application security.
finops:
- has_sources: true
  method: generated
  name: F5 Load Balancer Finops
  primary_unit: instance
  service_category: Application Delivery / Networking
  slug: f5-load-balancer-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/f5-load-balancer.png
layout: provider
modified: '2026-05-19'
name: F5 Load Balancer
nav: Providers
network: true
overview: 'F5 Load Balancer publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Config API, Data Groups API, Declarations API, and 14 more. Tagged areas include Application Delivery, BIG-IP, Load Balancer, Networking, and Traffic Management.


  The F5 Load Balancer catalog on APIs.io includes 1 Spectral governance ruleset.


  F5 Load Balancer''s developer surface includes authentication, developer portal, documentation, support, engineering blog, and 17 more developer resources.'
plans:
- name: F5 Load Balancer Plans Pricing
  plan_count: 4
  slug: f5-load-balancer-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 3
  name: F5 Load Balancer Rate Limits
  slug: f5-load-balancer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: F5 Load Balancer API Rules
  rule_count: 70
  severity_counts:
    error: 65
    hint: 0
    info: 2
    warn: 3
  slug: f5-load-balancer-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.29
  coverage:
    artifact_dirs: 21
    catalog_earned: 53.5
    catalog_earned_first_party: 0.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 13.6
    contract_quality: 58.5
    developer_ergonomics: 25.6
    discoverability: 71.4
    operational_transparency: 11.9
  previous_composite: 41.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 17
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/f5-load-balancer/f5-load-balancer-2026-06-20T180957.png
security:
- kind: authentication
  name: F5 Load Balancer Authentication
  slug: f5-load-balancer-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: F5 Load Balancer Domain Security
  slug: f5-load-balancer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: F5 Load Balancer Trust Center
  slug: f5-load-balancer-trust-center
  summary_line: PCI DSS, GDPR
slug: f5-load-balancer
tags:
- Application Delivery
- BIG-IP
- Load Balancer
- Networking
- Traffic Management
website: https://www.f5.com
---
