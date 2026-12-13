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
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Citrix NetScaler Agentic Access
  operation_count: 28
  slug: citrix-netscaler-agentic-access
  summary_line: 28 operations · 16 acting
api_count: 1
apis:
- description: The NetScaler Application Delivery Management (ADM) NITRO API provides programmatic access to manage, monitor, and orchestrate multiple NetScaler instances from a centralized platform, covering analyt
  name: NetScaler ADM NITRO API
  slug: netscaler-adm-nitro-api
- description: The NetScaler SDX NITRO API provides programmatic access to configure and manage NetScaler SDX appliances via REST interfaces, enabling provisioning and management of multiple virtual NetScaler instan
  name: NetScaler SDX NITRO API
  slug: netscaler-sdx-nitro-api
- description: NetScaler Next-Gen API is a modern declarative RESTful API built on the OpenAPI 3.0 specification that allows developers to programmatically configure NetScaler with an intuitive application-centric i
  name: NetScaler Next-Gen API
  slug: netscaler-next-gen-api
- baseURL: https://<netscaler-ip>/nitro/v1
  baseurl_source: declared
  description: Session-based authentication for the NITRO API. Obtain an authentication token via login, then include it as a cookie in subsequent requests.
  name: Citrix NetScaler Authentication API
  slug: citrix-netscaler-authentication-api
- baseURL: https://<netscaler-ip>/nitro/v1
  baseurl_source: declared
  description: Content switching virtual servers direct client requests to different load balancing virtual servers based on content switching policies that evaluate HTTP request attributes.
  name: Citrix NetScaler CS Virtual Server API
  slug: citrix-netscaler-cs-virtual-server-api
- baseURL: https://<netscaler-ip>/nitro/v1
  baseurl_source: declared
  description: Load balancing virtual servers accept incoming traffic and distribute it across backend services using configurable load balancing methods such as round robin, least connections, and more.
  name: Citrix NetScaler LB Virtual Server API
  slug: citrix-netscaler-lb-virtual-server-api
- baseURL: https://<netscaler-ip>/nitro/v1
  baseurl_source: declared
  description: NetScaler appliance configuration including IP address, network settings, HTTP ports, and system-level parameters. Supports save, clear, and diff operations.
  name: Citrix NetScaler NS Config API
  slug: citrix-netscaler-ns-config-api
- baseURL: https://<netscaler-ip>/nitro/v1
  baseurl_source: declared
  description: Real-time performance and health statistics for configured resources including virtual servers, services, and system metrics.
  name: Citrix NetScaler Statistics API
  slug: citrix-netscaler-statistics-api
- baseURL: https://<netscaler-ip>/nitro/v1
  baseurl_source: declared
  description: System-level resources for managing the NetScaler appliance including system information, files, users, groups, and global settings.
  name: Citrix NetScaler System API
  slug: citrix-netscaler-system-api
artifact_total: 76
collections:
- collection_type: postman
  name: Citrix NetScaler NITRO REST Authentication API
  slug: postman-citrix-netscaler-authentication-api
- collection_type: postman
  name: Citrix NetScaler NITRO REST Authentication CS Virtual Server API
  slug: postman-citrix-netscaler-cs-virtual-server-api
- collection_type: postman
  name: Citrix NetScaler NITRO REST Authentication LB Virtual Server API
  slug: postman-citrix-netscaler-lb-virtual-server-api
- collection_type: postman
  name: Citrix NetScaler NITRO REST Authentication NS Config API
  slug: postman-citrix-netscaler-ns-config-api
- collection_type: postman
  name: Citrix NetScaler NITRO REST Authentication Statistics API
  slug: postman-citrix-netscaler-statistics-api
- collection_type: postman
  name: Citrix NetScaler NITRO REST Authentication System API
  slug: postman-citrix-netscaler-system-api
- collection_type: open
  name: Citrix NetScaler NITRO REST Authentication API
  slug: open-citrix-netscaler-authentication-api
- collection_type: open
  name: Citrix NetScaler NITRO REST Authentication CS Virtual Server API
  slug: open-citrix-netscaler-cs-virtual-server-api
- collection_type: open
  name: Citrix NetScaler NITRO REST Authentication LB Virtual Server API
  slug: open-citrix-netscaler-lb-virtual-server-api
- collection_type: open
  name: Citrix NetScaler NITRO REST API
  slug: open-citrix-netscaler-nitro
- collection_type: open
  name: Citrix NetScaler NITRO REST Authentication NS Config API
  slug: open-citrix-netscaler-ns-config-api
- collection_type: open
  name: Citrix NetScaler NITRO REST Authentication Statistics API
  slug: open-citrix-netscaler-statistics-api
- collection_type: open
  name: Citrix NetScaler NITRO REST Authentication System API
  slug: open-citrix-netscaler-system-api
common:
- group: commercial
  href: https://artifacts.apis.io/citrix-netscaler/plans/citrix-netscaler-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/citrix-netscaler-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/citrix-netscaler/rate-limits/citrix-netscaler-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/citrix-netscaler-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/citrix-netscaler/finops/citrix-netscaler-finops.yml
  title: ''
  type: FinOps
  url: finops/citrix-netscaler-finops.yml
- group: other
  href: https://artifacts.apis.io/citrix-netscaler/capabilities/citrix-netscaler-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/citrix-netscaler-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/citrix-netscaler/overview
- group: agent
  href: https://artifacts.apis.io/citrix-netscaler/agentic-access/citrix-netscaler-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/citrix-netscaler-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/citrix-netscaler/security/citrix-netscaler-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citrix-netscaler-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/citrix-netscaler/authentication/citrix-netscaler-authentication.yml
  title: ''
  type: Authentication
  url: authentication/citrix-netscaler-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.netscaler.com/platform/apis
- group: docs
  title: ''
  type: Documentation
  url: https://developer-docs.netscaler.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.netscaler.com/
- group: build
  title: ''
  type: CLI
  url: https://developer-docs.netscaler.com/en-us/adc-command-reference-int/current-release.html
- group: company
  title: ''
  type: Blog
  url: https://www.netscaler.com/blog/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/netscaler
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/citrix
- group: operate
  title: ''
  type: Support
  url: https://www.netscaler.com/resources/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.com/
- group: start
  title: ''
  type: Signup
  url: https://onboarding.cloud.com/
- group: start
  title: ''
  type: Login
  url: https://citrix.cloud.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cloud.com/legal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cloud.com/legal
- group: other
  title: ''
  type: X
  url: https://x.com/NetScaler
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/netscaler
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.netscaler.com/en-us/citrix-adc/current-release/citrix-adc-release-notes.html
created: '2024'
description: Citrix NetScaler is an application delivery controller (ADC) that provides load balancing, traffic management, application security, and application acceleration capabilities for web applications and services.
examples:
- key_count: 6
  name: Citrix NetScaler Nitro Cs Vserver Cs Policy Binding Example
  slug: citrix-netscaler-nitro-cs-vserver-cs-policy-binding-example
- key_count: 46
  name: Citrix NetScaler Nitro Cs Vserver Example
  slug: citrix-netscaler-nitro-cs-vserver-example
- key_count: 19
  name: Citrix NetScaler Nitro Cs Vserver Stats Example
  slug: citrix-netscaler-nitro-cs-vserver-stats-example
- key_count: 66
  name: Citrix NetScaler Nitro Lb Vserver Example
  slug: citrix-netscaler-nitro-lb-vserver-example
- key_count: 8
  name: Citrix NetScaler Nitro Lb Vserver Service Binding Example
  slug: citrix-netscaler-nitro-lb-vserver-service-binding-example
- key_count: 45
  name: Citrix NetScaler Nitro Lb Vserver Stats Example
  slug: citrix-netscaler-nitro-lb-vserver-stats-example
- key_count: 3
  name: Citrix NetScaler Nitro Nitro Error Response Example
  slug: citrix-netscaler-nitro-nitro-error-response-example
- key_count: 3
  name: Citrix NetScaler Nitro Nitro Response Example
  slug: citrix-netscaler-nitro-nitro-response-example
- key_count: 30
  name: Citrix NetScaler Nitro Ns Config Example
  slug: citrix-netscaler-nitro-ns-config-example
- key_count: 8
  name: Citrix NetScaler Nitro System File Example
  slug: citrix-netscaler-nitro-system-file-example
features:
- Load balancing across multiple servers and protocols
- Content switching for routing traffic based on request attributes
- SSL offloading and acceleration
- Web Application Firewall for application security
- Global Server Load Balancing (GSLB)
- Application acceleration and optimization
- API gateway capabilities
- Health monitoring and auto-scaling
finops:
- has_sources: true
  method: generated
  name: Citrix NetScaler Finops
  primary_unit: ''
  service_category: Application Delivery
  slug: citrix-netscaler-finops
  template: false
image: https://www.citrix.com/content/dam/citrix/en_us/images/logos/citrix-logo.svg
json_schemas:
- name: CsVserverCsPolicyBinding
  property_count: 6
  slug: citrix-netscaler-nitro-cs-vserver-cs-policy-binding
- name: CsVserver
  property_count: 46
  slug: citrix-netscaler-nitro-cs-vserver
- name: CsVserverStats
  property_count: 19
  slug: citrix-netscaler-nitro-cs-vserver-stats
- name: LbVserver
  property_count: 66
  slug: citrix-netscaler-nitro-lb-vserver
- name: LbVserverServiceBinding
  property_count: 8
  slug: citrix-netscaler-nitro-lb-vserver-service-binding
- name: LbVserverStats
  property_count: 45
  slug: citrix-netscaler-nitro-lb-vserver-stats
- name: NitroErrorResponse
  property_count: 3
  slug: citrix-netscaler-nitro-nitro-error-response
- name: NitroResponse
  property_count: 3
  slug: citrix-netscaler-nitro-nitro-response
- name: NsConfig
  property_count: 30
  slug: citrix-netscaler-nitro-ns-config
- name: SystemFile
  property_count: 8
  slug: citrix-netscaler-nitro-system-file
- name: Citrix NetScaler Virtual Server
  property_count: 53
  slug: citrix-netscaler-vserver
json_structures:
- name: Citrix NetScaler Nitro Cs Vserver Cs Policy Binding Structure
  property_count: 6
  slug: citrix-netscaler-nitro-cs-vserver-cs-policy-binding-structure
- name: Citrix NetScaler Nitro Cs Vserver Stats Structure
  property_count: 19
  slug: citrix-netscaler-nitro-cs-vserver-stats-structure
- name: Citrix NetScaler Nitro Cs Vserver Structure
  property_count: 46
  slug: citrix-netscaler-nitro-cs-vserver-structure
- name: Citrix NetScaler Nitro Lb Vserver Service Binding Structure
  property_count: 8
  slug: citrix-netscaler-nitro-lb-vserver-service-binding-structure
- name: Citrix NetScaler Nitro Lb Vserver Stats Structure
  property_count: 45
  slug: citrix-netscaler-nitro-lb-vserver-stats-structure
- name: Citrix NetScaler Nitro Lb Vserver Structure
  property_count: 66
  slug: citrix-netscaler-nitro-lb-vserver-structure
- name: Citrix NetScaler Nitro Nitro Error Response Structure
  property_count: 3
  slug: citrix-netscaler-nitro-nitro-error-response-structure
- name: Citrix NetScaler Nitro Nitro Response Structure
  property_count: 3
  slug: citrix-netscaler-nitro-nitro-response-structure
- name: Citrix NetScaler Nitro Ns Config Structure
  property_count: 30
  slug: citrix-netscaler-nitro-ns-config-structure
- name: Citrix NetScaler Nitro System File Structure
  property_count: 8
  slug: citrix-netscaler-nitro-system-file-structure
jsonld:
- class_count: 0
  name: Citrix Netscaler Context
  property_count: 7
  slug: citrix-netscaler-context
- class_count: 0
  name: Citrix Netscaler Nitro Context
  property_count: 0
  slug: citrix-netscaler-nitro-context
layout: provider
modified: '2026-05-19'
name: Citrix NetScaler
nav: Providers
network: true
overview: 'Citrix NetScaler publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Authentication API, CS Virtual Server API, LB Virtual Server API, and 6 more. Tagged areas include API Gateway, Application Delivery Controller, Application Security, Load Balancing, and SSL Offloading.


  The Citrix NetScaler catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Citrix NetScaler''s developer surface includes authentication, developer portal, documentation, CLI, engineering blog, support, signup flow, and 17 more developer resources.'
plans:
- name: Citrix NetScaler Plans Pricing
  plan_count: 4
  slug: citrix-netscaler-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 3
  name: Citrix NetScaler Rate Limits
  slug: citrix-netscaler-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Citrix NetScaler — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: citrix-netscaler-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Citrix NetScaler API Rules
  rule_count: 16
  severity_counts:
    error: 8
    hint: 0
    info: 0
    warn: 8
  slug: citrix-netscaler-spectral-rules
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.9
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.9
    catalog_earned_first_party: 0.0
    catalog_gap: 57.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 68.2
    developer_ergonomics: 73.3
    discoverability: 66.1
    operational_transparency: 33.3
  previous_composite: 50.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/citrix-netscaler/citrix-netscaler-2026-06-20T174413.png
security:
- kind: authentication
  name: Citrix NetScaler Authentication
  slug: citrix-netscaler-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Citrix NetScaler Domain Security
  slug: citrix-netscaler-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: citrix-netscaler
tags:
- API Gateway
- Application Delivery Controller
- Application Security
- Load Balancing
- SSL Offloading
- Traffic Management
- Web Application Firewall
use_cases:
- Distributing web traffic across backend servers for high availability
- Securing applications with WAF and DDoS protection
- Offloading SSL processing from application servers
- Routing API traffic through an application delivery controller
- Managing multi-cloud and hybrid application delivery
website: https://www.netscaler.com/platform/apis
---
