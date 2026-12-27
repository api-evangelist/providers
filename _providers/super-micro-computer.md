---
access_model:
  confidence: medium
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
  - security
  trial: false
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
- acting_count: 12
  human_in_the_loop: 2
  name: Super Micro Computer Agentic Access
  operation_count: 35
  slug: super-micro-computer-agentic-access
  summary_line: 35 operations · 12 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://{bmc-ip}/redfish/v1
  baseurl_source: declared
  description: User account management
  name: Super Micro Computer Accounts API
  slug: super-micro-computer-accounts-api
- baseURL: https://{bmc-ip}/redfish/v1
  baseurl_source: declared
  description: Chassis management including power and thermal
  name: Super Micro Computer Chassis API
  slug: super-micro-computer-chassis-api
- baseURL: https://{bmc-ip}/redfish/v1
  baseurl_source: declared
  description: Event subscription and notification management
  name: Super Micro Computer Event Service API
  slug: super-micro-computer-event-service-api
- baseURL: https://{bmc-ip}/redfish/v1
  baseurl_source: declared
  description: BMC manager configuration and management
  name: Super Micro Computer Managers API
  slug: super-micro-computer-managers-api
- baseURL: https://{bmc-ip}/redfish/v1
  baseurl_source: declared
  description: Network interface management
  name: Super Micro Computer Network API
  slug: super-micro-computer-network-api
- baseURL: https://{bmc-ip}/redfish/v1
  baseurl_source: declared
  description: Root service discovery and metadata
  name: Super Micro Computer Service Root API
  slug: super-micro-computer-service-root-api
- baseURL: https://{bmc-ip}/redfish/v1
  baseurl_source: declared
  description: Session authentication and management
  name: Super Micro Computer Sessions API
  slug: super-micro-computer-sessions-api
- baseURL: https://{bmc-ip}/redfish/v1
  baseurl_source: declared
  description: Storage controller and drive management
  name: Super Micro Computer Storage API
  slug: super-micro-computer-storage-api
- baseURL: https://{bmc-ip}/redfish/v1
  baseurl_source: declared
  description: Computer system management and health monitoring
  name: Super Micro Computer Systems API
  slug: super-micro-computer-systems-api
- baseURL: https://{bmc-ip}/redfish/v1
  baseurl_source: declared
  description: Firmware and BIOS update management
  name: Super Micro Computer Update Service API
  slug: super-micro-computer-update-service-api
artifact_total: 35
collections:
- collection_type: open
  name: Supermicro Redfish Accounts API
  slug: open-super-micro-computer-accounts-api
- collection_type: open
  name: Supermicro Redfish Accounts Chassis API
  slug: open-super-micro-computer-chassis-api
- collection_type: open
  name: Supermicro Redfish Accounts Event Service API
  slug: open-super-micro-computer-event-service-api
- collection_type: open
  name: Supermicro Redfish Accounts Managers API
  slug: open-super-micro-computer-managers-api
- collection_type: open
  name: Supermicro Redfish Accounts Network API
  slug: open-super-micro-computer-network-api
- collection_type: open
  name: Supermicro Redfish Accounts Service Root API
  slug: open-super-micro-computer-service-root-api
- collection_type: open
  name: Supermicro Redfish Accounts Sessions API
  slug: open-super-micro-computer-sessions-api
- collection_type: open
  name: Supermicro Redfish Accounts Storage API
  slug: open-super-micro-computer-storage-api
- collection_type: open
  name: Supermicro Redfish Accounts Systems API
  slug: open-super-micro-computer-systems-api
- collection_type: open
  name: Supermicro Redfish Accounts Update Service API
  slug: open-super-micro-computer-update-service-api
- collection_type: open
  name: Supermicro Redfish API
  slug: open-supermicro-redfish
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/super-micro-computer/overview
- group: commercial
  href: https://artifacts.apis.io/super-micro-computer/plans/super-micro-computer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/super-micro-computer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/super-micro-computer/rate-limits/super-micro-computer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/super-micro-computer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/super-micro-computer/finops/super-micro-computer-finops.yml
  title: ''
  type: FinOps
  url: finops/super-micro-computer-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://learn-more.supermicro.com/data-center-stories
- group: company
  title: ''
  type: BlogRSS
  url: https://learn-more.supermicro.com/data-center-stories/rss.xml
- group: other
  href: https://artifacts.apis.io/super-micro-computer/capabilities/super-micro-computer-capability-edges.yml
  title: Super Micro Computer Business Capability Map
  type: CapabilityMap
  url: capabilities/super-micro-computer-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/supermicro/redfish/issues
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/supermicro/redfish/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/super-micro-computer/agentic-access/super-micro-computer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/super-micro-computer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/super-micro-computer/security/super-micro-computer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/super-micro-computer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/super-micro-computer/authentication/super-micro-computer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/super-micro-computer-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/supermicro
- group: company
  title: ''
  type: Website
  url: https://www.supermicro.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.supermicro.com/en/solutions/management-software
- group: docs
  title: ''
  type: Documentation
  url: https://www.supermicro.com/manuals/other/redfish-ref-guide-html/Content/general-content/introduction.htm
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/supermicro
- group: company
  title: ''
  type: Blog
  url: https://www.supermicro.com/en/newsroom
- group: operate
  title: ''
  type: Support
  url: https://www.supermicro.com/en/support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.supermicro.com/en/products/servers
created: '2026-03-21'
description: Super Micro Computer (Supermicro) is a global leader in high-performance, high-efficiency server technology and innovation, providing complete server, storage, and networking solutions for data center, cloud, AI, and edge applications. Supermicro exposes its server management capabilities through the DMTF Redfish RESTful API standard, enabling programmatic management of servers, storage, and networking hardware via BMC.
examples:
- key_count: 2
  name: Supermicro Create Session Example
  slug: supermicro-create-session-example
- key_count: 2
  name: Supermicro Get System Example
  slug: supermicro-get-system-example
- key_count: 2
  name: Supermicro Reset System Example
  slug: supermicro-reset-system-example
finops:
- has_sources: false
  method: generated
  name: Super Micro Computer Finops
  primary_unit: request
  service_category: API
  slug: super-micro-computer-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/super-micro-computer.png
json_schemas:
- name: Supermicro Computer System
  property_count: 15
  slug: supermicro-computer-system
json_structures:
- name: Supermicro Computer System Structure
  property_count: 0
  slug: supermicro-computer-system-structure
jsonld:
- class_count: 11
  name: Super Micro Computer Context
  property_count: 14
  slug: super-micro-computer-context
layout: provider
modified: '2026-10-06'
name: Super Micro Computer
nav: Providers
network: true
overview: 'Super Micro Computer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Accounts API, Chassis API, Event Service API, and 7 more. Tagged areas include Servers, Data Center, Hardware, Server Management, and Redfish.


  The Super Micro Computer catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Super Micro Computer''s developer surface includes engineering blog, authentication, documentation, support, pricing, and 15 more developer resources.'
plans:
- name: Super Micro Computer Plans Pricing
  plan_count: 3
  slug: super-micro-computer-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: Super Micro Computer Rate Limits
  slug: super-micro-computer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Super Micro Computer — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: super-micro-computer-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 10
  extends: []
  name: Super Micro Computer — supermicro redfish rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 6
  slug: supermicro-redfish-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: base
      contribution: -3.51
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.34
  coverage:
    artifact_dirs: 21
    catalog_earned: 67.2
    catalog_earned_first_party: 0.0
    catalog_gap: 47.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 68.2
    developer_ergonomics: 29.1
    discoverability: 66.1
    operational_transparency: 11.9
  open_source:
    applies: true
    score: 0.0
  previous_composite: 30.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/super-micro-computer/super-micro-computer-2026-06-20T194706.png
security:
- kind: authentication
  name: Super Micro Computer Authentication
  slug: super-micro-computer-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Super Micro Computer Domain Security
  slug: super-micro-computer-domain-security
  summary_line: TLSv1.3 · DMARC
slug: super-micro-computer
tags:
- Servers
- Data Center
- Hardware
- Server Management
- Redfish
- BMC
- IPMI
- Fortune 500
- Infrastructure
- Cloud
website: https://www.supermicro.com
---
