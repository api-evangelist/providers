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
    error_semantics: derived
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
    pagination_ratio: paginated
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
  score: 22.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Cisco Secure Client Agentic Access
  operation_count: 15
  slug: cisco-secure-client-agentic-access
  summary_line: 15 operations · 9 acting
api_count: 1
apis:
- description: The Cisco Secure Firewall Management Center API configures remote-access VPN gateways, group policies, and Secure Client profiles distributed to endpoints. Authentication uses a token generated via th
  name: Cisco Secure Firewall Management Center API
  slug: secure-firewall-management-api
- description: The Cisco Identity Services Engine External RESTful Services (ERS) API manages the network access control plane that Secure Client integrates with for posture assessment and policy enforcement. Endpoi
  name: Cisco ISE ERS API
  slug: ise-ers-api
- description: 'The Cisco Umbrella API exposes the cloud-delivered DNS, secure web gateway, and roaming protection services that integrate with the Secure Client Umbrella module. Authentication uses OAuth 2.0 client '
  name: Cisco Umbrella API
  slug: umbrella-api
- description: The Duo Admin API configures multi-factor authentication policies, users, groups, and integrations used by Secure Client deployments for ZTNA and adaptive authentication. Authentication uses an HMAC s
  name: Cisco Duo Admin API
  slug: duo-admin-api
- description: The Cisco Secure Access API is the management interface for Cisco's converged SSE platform that Secure Client connects to as a SASE endpoint agent. Endpoints cover network tunnels, ZTNA application de
  name: Cisco Secure Access API
  slug: secure-access-api
- baseURL: https://{fmcHost}
  baseurl_source: declared
  description: The Authentication API from Cisco Secure Client — 2 operation(s) for authentication.
  name: Cisco Secure Client Authentication API
  slug: cisco-secure-client-authentication-api
- baseURL: https://{fmcHost}
  baseurl_source: declared
  description: The Devices API from Cisco Secure Client — 2 operation(s) for devices.
  name: Cisco Secure Client Devices API
  slug: cisco-secure-client-devices-api
- baseURL: https://{fmcHost}
  baseurl_source: declared
  description: The Hosts API from Cisco Secure Client — 1 operation(s) for hosts.
  name: Cisco Secure Client Hosts API
  slug: cisco-secure-client-hosts-api
- baseURL: https://{fmcHost}
  baseurl_source: declared
  description: The NetworkObjects API from Cisco Secure Client — 1 operation(s) for networkobjects.
  name: Cisco Secure Client NetworkObjects API
  slug: cisco-secure-client-networkobjects-api
- baseURL: https://api.umbrella.com
  baseurl_source: declared
  description: The Access Policies API from Cisco Secure Client — 1 operation(s) for access policies.
  name: Cisco Secure Client Access Policies API
  slug: cisco-secure-client-access-policies-api
- baseURL: https://api.umbrella.com
  baseurl_source: declared
  description: The Access Rules API from Cisco Secure Client — 1 operation(s) for access rules.
  name: Cisco Secure Client Access Rules API
  slug: cisco-secure-client-access-rules-api
artifact_total: 31
collections:
- collection_type: open
  name: Cisco Secure Firewall Management Center API (Secure Client management plane) AccessPolicies API
  slug: open-cisco-secure-client-accesspolicies-api
- collection_type: open
  name: Cisco Secure Firewall Management Center API (Secure Client management plane) AccessPolicies AccessRules API
  slug: open-cisco-secure-client-accessrules-api
- collection_type: open
  name: Cisco Secure Firewall Management Center API (Secure Client management plane) AccessPolicies Authentication API
  slug: open-cisco-secure-client-authentication-api
- collection_type: open
  name: Cisco Secure Firewall Management Center API (Secure Client management plane) AccessPolicies Devices API
  slug: open-cisco-secure-client-devices-api
- collection_type: open
  name: Cisco Secure Firewall Management Center API (Secure Client management plane) AccessPolicies Hosts API
  slug: open-cisco-secure-client-hosts-api
- collection_type: open
  name: Cisco Secure Firewall Management Center API (Secure Client management plane) AccessPolicies NetworkObjects API
  slug: open-cisco-secure-client-networkobjects-api
- collection_type: open
  name: Cisco Secure Firewall Management Center API (Secure Client management plane)
  slug: open-cisco-secure-client
common:
- group: design
  href: https://artifacts.apis.io/cisco-secure-client/vocabulary/cisco-secure-client-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cisco-secure-client-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cisco-secure-client/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cisco-secure-client/data-model/cisco-secure-client-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cisco-secure-client-data-model.yml
- group: design
  href: https://artifacts.apis.io/cisco-secure-client/conventions/cisco-secure-client-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cisco-secure-client-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html
- group: design
  href: https://artifacts.apis.io/cisco-secure-client/lifecycle/cisco-secure-client-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cisco-secure-client-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cisco-secure-client/errors/cisco-secure-client-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cisco-secure-client-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cisco-secure-client/conformance/cisco-secure-client-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cisco-secure-client-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cisco-secure-client/llms/cisco-secure-client-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cisco-secure-client-llms.txt
- group: auth
  href: https://artifacts.apis.io/cisco-secure-client/well-known/cisco-secure-client-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cisco-secure-client-security.txt
- group: auth
  href: https://artifacts.apis.io/cisco-secure-client/well-known/cisco-secure-client-duo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cisco-secure-client-duo-security.txt
- group: agent
  href: https://artifacts.apis.io/cisco-secure-client/well-known/cisco-secure-client-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cisco-secure-client-well-known.yml
- group: other
  href: https://artifacts.apis.io/cisco-secure-client/hosts/cisco-secure-client-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cisco-secure-client-hosts.yml
- group: other
  href: https://artifacts.apis.io/cisco-secure-client/vendors/cisco-secure-client-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cisco-secure-client-vendors.yml
- group: build
  href: https://artifacts.apis.io/cisco-secure-client/packages/cisco-secure-client-packages.yml
  title: ''
  type: SDKs
  url: packages/cisco-secure-client-packages.yml
- group: build
  href: https://artifacts.apis.io/cisco-secure-client/packages/cisco-secure-client-packages.yml
  title: ''
  type: Packages
  url: packages/cisco-secure-client-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://securitydocs.cisco.com/api/v0/apps?appId=SccPlatformGsg&topic=gsg_new_cust
- group: docs
  title: ''
  type: Documentation
  url: https://docs.umbrella.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cisco
- group: commercial
  href: https://artifacts.apis.io/cisco-secure-client/plans/cisco-secure-client-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cisco-secure-client-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cisco-secure-client/rate-limits/cisco-secure-client-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cisco-secure-client-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-secure-client/finops/cisco-secure-client-finops.yml
  title: ''
  type: FinOps
  url: finops/cisco-secure-client-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.cisco.com/site/us/en/products/security/secure-client/index.html
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: agent
  href: https://artifacts.apis.io/cisco-secure-client/agentic-access/cisco-secure-client-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cisco-secure-client-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cisco-secure-client/security/cisco-secure-client-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cisco-secure-client-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cisco-secure-client/security/cisco-secure-client-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cisco-secure-client-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cisco-secure-client/authentication/cisco-secure-client-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cisco-secure-client-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.cisco.com/
- group: operate
  title: ''
  type: Support
  url: https://www.cisco.com/c/en/us/support/index.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cisco.com/
- group: operate
  title: ''
  type: Community
  url: https://community.cisco.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cisco.com/c/en/us/about/legal/privacy-full.html
- group: design
  href: https://artifacts.apis.io/cisco-secure-client/json-ld/cisco-secure-client-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cisco-secure-client-context.jsonld
- group: design
  href: https://artifacts.apis.io/cisco-secure-client/rules/cisco-secure-client-rules.yml
  title: ''
  type: Spectral
  url: rules/cisco-secure-client-rules.yml
created: '2024-01-01'
description: Cisco Secure Client (formerly AnyConnect) is the unified endpoint agent for Cisco security and connectivity, delivering VPN, Zero Trust Network Access, endpoint posture, network visibility, and secure web access from a single installer. Programmatic interfaces are exposed indirectly through Cisco Secure Firewall (ASA, FTD), Cisco Identity Services Engine (ISE), Cisco Secure Access, Umbrella, and Duo. There is no single public REST surface for the client itself; integration is achieved through profile XML packages, MDM-deployed configuration, and the management plane APIs exposed by these adjacent Cisco services.
finops:
- has_sources: false
  method: generated
  name: Cisco Secure Client Finops
  primary_unit: request
  service_category: API
  slug: cisco-secure-client-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cisco-secure-client.png
json_schemas:
- name: AccessPolicy
  property_count: 5
  slug: cisco-secure-client-access-policy
- name: DeviceRecordList
  property_count: 3
  slug: cisco-secure-client-device-record-list
- name: DeviceRecord
  property_count: 13
  slug: cisco-secure-client-device-record
jsonld:
- class_count: 18
  name: Cisco Secure Client Context
  property_count: 0
  slug: cisco-secure-client-context
layout: provider
modified: '2026-11-25'
name: Cisco Secure Client
nav: Providers
network: true
overview: 'Cisco Secure Client publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Authentication API, Devices API, Hosts API, and 8 more. Tagged areas include Endpoint Security, Remote Access, Security, VPN, and Zero Trust.


  The Cisco Secure Client catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cisco Secure Client''s developer surface includes getting-started guide, documentation, authentication, developer portal, support, and 30 more developer resources.'
plans:
- name: Cisco Secure Client Plans Pricing
  plan_count: 3
  slug: cisco-secure-client-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Cisco Secure Client Rate Limits
  slug: cisco-secure-client-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Cisco Secure Client API Rules
  rule_count: 5
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 2
  slug: cisco-secure-client-rules
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.19
  coverage:
    artifact_dirs: 34
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 19.7
    contract_quality: 61.0
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 43.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cisco-secure-client/cisco-secure-client-2026-06-20T174400.png
security:
- kind: authentication
  name: Cisco Secure Client Authentication
  slug: cisco-secure-client-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Cisco Secure Client Domain Security
  slug: cisco-secure-client-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cisco Secure Client Vulnerability Disclosure
  slug: cisco-secure-client-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: manage-access-rules
  slug: cisco-secure-client-manage-access-rules
  url: https://artifacts.apis.io/cisco-secure-client/skills/cisco-secure-client-manage-access-rules.md
slug: cisco-secure-client
tags:
- Endpoint Security
- Remote Access
- Security
- VPN
- Zero Trust
website: https://www.cisco.com/site/us/en/products/security/secure-client/index.html
---
