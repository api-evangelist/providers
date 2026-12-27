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
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: WatchGuard Agentic Access
  operation_count: 33
  slug: watchguard-agentic-access
  summary_line: 33 operations · 15 acting
api_count: 2
apis:
- baseURL: https://api.usa.cloud.watchguard.com/rest
  baseurl_source: spec
  description: Manage WatchGuard Cloud accounts and sub-accounts.
  name: WatchGuard Accounts API
  slug: watchguard-accounts-api
- baseURL: https://api.usa.cloud.watchguard.com/rest
  baseurl_source: spec
  description: Activate hardware devices and software licenses.
  name: WatchGuard Activations API
  slug: watchguard-activations-api
- baseURL: https://api.usa.cloud.watchguard.com/rest
  baseurl_source: spec
  description: Allocate and deallocate assets to managed accounts.
  name: WatchGuard Allocations API
  slug: watchguard-allocations-api
- baseURL: https://api.usa.cloud.watchguard.com/rest
  baseurl_source: spec
  description: Retrieve audience tokens for managed account API access.
  name: WatchGuard Authorization API
  slug: watchguard-authorization-api
- baseURL: https://api.usa.cloud.watchguard.com/rest/endpoint-security/management/api/v1
  baseurl_source: spec
  description: Manage endpoint security configurations.
  name: WatchGuard Configurations API
  slug: watchguard-configurations-api
- baseURL: https://api.usa.cloud.watchguard.com/rest/endpoint-security/management/api/v1
  baseurl_source: spec
  description: Perform actions on endpoint devices such as isolation and scanning.
  name: WatchGuard Device Actions API
  slug: watchguard-device-actions-api
- baseURL: https://api.usa.cloud.watchguard.com/rest/endpoint-security/management/api/v1
  baseurl_source: spec
  description: Manage and query endpoint devices.
  name: WatchGuard Devices API
  slug: watchguard-devices-api
- baseURL: https://api.usa.cloud.watchguard.com/rest/endpoint-security/management/api/v1
  baseurl_source: spec
  description: Retrieve endpoint security license information.
  name: WatchGuard Licenses API
  slug: watchguard-licenses-api
- baseURL: https://api.usa.cloud.watchguard.com/rest
  baseurl_source: spec
  description: Manage WatchGuard Cloud operator users.
  name: WatchGuard Operators API
  slug: watchguard-operators-api
- baseURL: https://api.usa.cloud.watchguard.com/rest/endpoint-security/management/api/v1
  baseurl_source: spec
  description: Retrieve risk assessment summaries and detected risks.
  name: WatchGuard Risk Assessment API
  slug: watchguard-risk-assessment-api
- baseURL: https://api.usa.cloud.watchguard.com/rest/endpoint-security/management/api/v1
  baseurl_source: spec
  description: Retrieve security event data and overviews.
  name: WatchGuard Security Events API
  slug: watchguard-security-events-api
artifact_total: 40
collections:
- collection_type: open
  name: WatchGuard Cloud Platform Accounts API
  slug: open-watchguard-accounts-api
- collection_type: open
  name: WatchGuard Cloud Platform Accounts Activations API
  slug: open-watchguard-activations-api
- collection_type: open
  name: WatchGuard Cloud Platform Accounts Allocations API
  slug: open-watchguard-allocations-api
- collection_type: open
  name: WatchGuard Cloud Platform Accounts Authorization API
  slug: open-watchguard-authorization-api
- collection_type: open
  name: WatchGuard Cloud Platform API
  slug: open-watchguard-cloud-platform
- collection_type: open
  name: WatchGuard Cloud Platform Accounts Configurations API
  slug: open-watchguard-configurations-api
- collection_type: open
  name: WatchGuard Cloud Platform Accounts Device Actions API
  slug: open-watchguard-device-actions-api
- collection_type: open
  name: WatchGuard Cloud Platform Accounts Devices API
  slug: open-watchguard-devices-api
- collection_type: open
  name: WatchGuard Endpoint Security Management API
  slug: open-watchguard-endpoint-security
- collection_type: open
  name: WatchGuard Cloud Platform Accounts Licenses API
  slug: open-watchguard-licenses-api
- collection_type: open
  name: WatchGuard Cloud Platform Accounts Operators API
  slug: open-watchguard-operators-api
- collection_type: open
  name: WatchGuard Cloud Platform Accounts Risk Assessment API
  slug: open-watchguard-risk-assessment-api
- collection_type: open
  name: WatchGuard Cloud Platform Accounts Security Events API
  slug: open-watchguard-security-events-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/watchguard/overview
- group: commercial
  href: https://artifacts.apis.io/watchguard/plans/watchguard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/watchguard-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/watchguard/rate-limits/watchguard-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/watchguard-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/watchguard/finops/watchguard-finops.yml
  title: ''
  type: FinOps
  url: finops/watchguard-finops.yml
- group: other
  href: https://artifacts.apis.io/watchguard/capabilities/watchguard-capability-edges.yml
  title: WatchGuard Business Capability Map
  type: CapabilityMap
  url: capabilities/watchguard-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/watchguard/agentic-access/watchguard-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/watchguard-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/watchguard/security/watchguard-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/watchguard-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/watchguard/security/watchguard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/watchguard-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/watchguard/authentication/watchguard-authentication.yml
  title: ''
  type: Authentication
  url: authentication/watchguard-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WatchGuard
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/watchguard-technologies
- group: company
  title: ''
  type: Website
  url: https://www.watchguard.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.watchguard.com/help/docs/API/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.cloud.watchguard.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.watchguard.com/help/docs/API/Content/en-US/api_get_started/get_started.html
- group: docs
  href: https://artifacts.apis.io/watchguard/openapi/_original/watchguard-cloud-platform-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/watchguard-cloud-platform-openapi.yml
- group: docs
  href: https://artifacts.apis.io/watchguard/openapi/_original/watchguard-endpoint-security-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/watchguard-endpoint-security-openapi.yml
- group: design
  href: https://artifacts.apis.io/watchguard/rules/watchguard-rules.yml
  title: ''
  type: SpectralRules
  url: rules/watchguard-rules.yml
- group: docs
  href: https://artifacts.apis.io/watchguard/json-schema/watchguard-device-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/watchguard-device-schema.json
- group: design
  href: https://artifacts.apis.io/watchguard/json-structure/watchguard-device-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/watchguard-device-structure.json
- group: design
  href: https://artifacts.apis.io/watchguard/json-ld/watchguard-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/watchguard-context.jsonld
- group: design
  href: https://artifacts.apis.io/watchguard/vocabulary/watchguard-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/watchguard-vocabulary.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.cloud.watchguard.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.watchguard.com/wgrd-news/blog/feed
created: '2025-02-17'
description: WatchGuard provides cloud-managed network and endpoint security solutions including Firebox next-generation firewalls, WatchGuard Endpoint Security (WES), AuthPoint multi-factor authentication, and WatchGuard Wi-Fi. WatchGuard Cloud is the unified management platform exposing RESTful APIs for account management, device activation, asset allocation, endpoint device management, security event monitoring, and operator administration.
examples:
- key_count: 3
  name: WatchGuard Activatedevice Example
  slug: watchguard-activateDevice-example
- key_count: 3
  name: WatchGuard Getaccount Example
  slug: watchguard-getAccount-example
- key_count: 3
  name: WatchGuard Isolatedevices Example
  slug: watchguard-isolateDevices-example
- key_count: 3
  name: WatchGuard Listdevices Example
  slug: watchguard-listDevices-example
finops:
- has_sources: false
  method: generated
  name: WatchGuard Finops
  primary_unit: request
  service_category: API
  slug: watchguard-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/watchguard.png
json_schemas:
- name: WatchGuard Endpoint Device
  property_count: 9
  slug: watchguard-device
json_structures:
- name: WatchGuard Device Structure
  property_count: 0
  slug: watchguard-device-structure
jsonld:
- class_count: 9
  name: Watchguard Context
  property_count: 19
  slug: watchguard-context
layout: provider
modified: '2026-05-19'
name: WatchGuard
nav: Providers
network: true
overview: 'WatchGuard publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Accounts API, Activations API, Allocations API, and 8 more. Tagged areas include Cloud Security, Endpoint Security, Firewall, MFA, and Network Security.


  The WatchGuard catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  WatchGuard''s developer surface includes authentication, documentation, getting-started guide, engineering blog, and 20 more developer resources.'
plans:
- name: WatchGuard Plans Pricing
  plan_count: 3
  slug: watchguard-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: WatchGuard Rate Limits
  slug: watchguard-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: WatchGuard — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: watchguard-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: WatchGuard API Rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 0
    warning: 4
  slug: watchguard-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.41
  coverage:
    artifact_dirs: 22
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 66.9
    developer_ergonomics: 36.0
    discoverability: 64.3
    operational_transparency: 21.4
  previous_composite: 38.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/watchguard/watchguard-2026-06-20T201244.png
security:
- kind: authentication
  name: WatchGuard Authentication
  slug: watchguard-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: WatchGuard Domain Security
  slug: watchguard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: WatchGuard Vulnerability Disclosure
  slug: watchguard-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: watchguard
tags:
- Cloud Security
- Endpoint Security
- Firewall
- MFA
- Network Security
- Zero Trust
website: https://www.watchguard.com
---
