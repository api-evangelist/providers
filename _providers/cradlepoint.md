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
  - '{''url'': ''https://cradlepoint.com'', ''status'': 301, ''note'': ''declared website redirects to https://cradlepoint.ericsson.com/ — a different registrable domain (cradlepoint.com -> ericsson.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    pagination_ratio: partial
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
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Cradlepoint Agentic Access
  operation_count: 14
  slug: cradlepoint-agentic-access
  summary_line: 14 operations · 3 acting
api_count: 1
apis:
- description: The next-generation NetCloud Manager API. Documented with OpenAPI 3.0, authenticated with bearer tokens, designed for improved performance, stability, and usability over API v2. Coexists with v2 durin
  name: Cradlepoint NetCloud Manager API v3
  slug: netcloud-manager-api-v3
- description: Outbound HTTP destinations (alert_push_destinations) configured via the NCM API or UI to receive real-time JSON alert payloads when NCM alert rules fire (router offline, signal degradation, configurat
  name: Cradlepoint NetCloud Alert Webhooks
  slug: netcloud-webhooks
- description: On-router Python SDK and toolchain (the "SDK" / "Router SDK") for building and deploying custom applications onto Cradlepoint routers running NetCloud OS. Lets developers write Python apps that read r
  name: Cradlepoint NetCloud Router SDK
  slug: netcloud-router-sdk
- baseURL: https://www.cradlepointecm.com/api/v2/
  baseurl_source: declared
  description: Account and subaccount management
  name: Cradlepoint Accounts API
  slug: cradlepoint-accounts-api
- baseURL: https://www.cradlepointecm.com/api/v2/
  baseurl_source: declared
  description: Outbound webhook destinations for alert delivery
  name: Cradlepoint AlertPushDestinations API
  slug: cradlepoint-alertpushdestinations-api
- baseURL: https://www.cradlepointecm.com/api/v2/
  baseurl_source: declared
  description: Generated alerts
  name: Cradlepoint Alerts API
  slug: cradlepoint-alerts-api
- baseURL: https://www.cradlepointecm.com/api/v2/
  baseurl_source: declared
  description: Logical device groupings
  name: Cradlepoint Groups API
  slug: cradlepoint-groups-api
- baseURL: https://www.cradlepointecm.com/api/v2/
  baseurl_source: declared
  description: Current and historical router location
  name: Cradlepoint Locations API
  slug: cradlepoint-locations-api
- baseURL: https://www.cradlepointecm.com/api/v2/
  baseurl_source: declared
  description: Modems, WAN devices, and network interfaces on routers
  name: Cradlepoint NetDevices API
  slug: cradlepoint-netdevices-api
- baseURL: https://www.cradlepointecm.com/api/v2/
  baseurl_source: declared
  description: Router (edge device) management
  name: Cradlepoint Routers API
  slug: cradlepoint-routers-api
- baseURL: https://www.cradlepointecm.com/api/v2/
  baseurl_source: declared
  description: Audit / activity logs across accounts
  name: Cradlepoint Activity Logs API
  slug: cradlepoint-activity-logs-api
- baseURL: https://www.cradlepointecm.com/api/v2/
  baseurl_source: declared
  description: Alert monitoring rule configuration
  name: Cradlepoint Alert Rules API
  slug: cradlepoint-alert-rules-api
artifact_total: 36
collections:
- collection_type: open
  name: Cradlepoint NetCloud Manager API v2 Accounts API
  slug: open-cradlepoint-accounts-api
- collection_type: open
  name: Cradlepoint NetCloud Manager API v2 Accounts ActivityLogs API
  slug: open-cradlepoint-activitylogs-api
- collection_type: open
  name: Cradlepoint NetCloud Manager API v2 Accounts AlertPushDestinations API
  slug: open-cradlepoint-alertpushdestinations-api
- collection_type: open
  name: Cradlepoint NetCloud Manager API v2 Accounts AlertRules API
  slug: open-cradlepoint-alertrules-api
- collection_type: open
  name: Cradlepoint NetCloud Manager API v2 Accounts Alerts API
  slug: open-cradlepoint-alerts-api
- collection_type: open
  name: Cradlepoint NetCloud Manager API v2 Accounts Groups API
  slug: open-cradlepoint-groups-api
- collection_type: open
  name: Cradlepoint NetCloud Manager API v2 Accounts Locations API
  slug: open-cradlepoint-locations-api
- collection_type: open
  name: Cradlepoint NetCloud Manager API v2
  slug: open-cradlepoint-netcloud-manager-api-v2
- collection_type: open
  name: Cradlepoint NetCloud Manager API v2 Accounts NetDevices API
  slug: open-cradlepoint-netdevices-api
- collection_type: open
  name: Cradlepoint NetCloud Manager API v2 Accounts Routers API
  slug: open-cradlepoint-routers-api
common:
- group: other
  href: https://artifacts.apis.io/cradlepoint/capabilities/cradlepoint-capability-edges.yml
  title: Cradlepoint Business Capability Map
  type: CapabilityMap
  url: capabilities/cradlepoint-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cradlepoint/agentic-access/cradlepoint-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cradlepoint-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cradlepoint/security/cradlepoint-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cradlepoint-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cradlepoint/security/cradlepoint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cradlepoint-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cradlepoint/authentication/cradlepoint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cradlepoint-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://cradlepoint.com
- group: other
  title: ''
  type: Company
  url: https://cradlepoint.com/about-us/
- group: other
  title: ''
  type: Products
  url: https://cradlepoint.com/products/
- group: other
  title: ''
  type: NetCloud
  url: https://cradlepoint.com/products/netcloud-service/
- group: other
  title: ''
  type: NetCloudSASE
  url: https://cradlepoint.com/products/netcloud-sase/
- group: other
  title: ''
  type: Private5G
  url: https://cradlepoint.com/products/private-5g/
- group: other
  title: ''
  type: Developer
  url: https://developer.cradlepoint.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cradlepoint.com/
- group: operate
  title: ''
  type: Support
  url: https://customer.cradlepoint.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/cradlepoint
- group: build
  title: ''
  type: APISamples
  url: https://github.com/cradlepoint/api-samples
- group: build
  title: ''
  type: SDKSamples
  url: https://github.com/cradlepoint/sdk-samples
- group: build
  title: ''
  type: ContainerSamples
  url: https://github.com/cradlepoint/container-samples
- group: company
  title: ''
  type: Blog
  url: https://cradlepoint.com/resources/blog/
- group: company
  title: ''
  type: News
  url: https://cradlepoint.com/news-events/
- group: commercial
  title: ''
  type: Pricing
  url: https://cradlepoint.com/lets-talk/
- group: company
  title: ''
  type: Careers
  url: https://cradlepoint.com/about-us/careers/
- group: operate
  title: ''
  type: Contact
  url: https://cradlepoint.com/lets-talk/
- group: other
  title: ''
  type: Ericsson
  url: https://www.ericsson.com/en/enterprise-wireless-solutions
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/cradlepoint
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cradlepoint
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Cradlepoint
- group: commercial
  href: https://artifacts.apis.io/cradlepoint/plans/cradlepoint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cradlepoint-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cradlepoint/rate-limits/cradlepoint-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cradlepoint-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cradlepoint/finops/cradlepoint-finops.yml
  title: ''
  type: FinOps
  url: finops/cradlepoint-finops.yml
- group: design
  href: https://artifacts.apis.io/cradlepoint/vocabulary/cradlepoint-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cradlepoint-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cradlepoint/rules/cradlepoint-rules.yml
  title: ''
  type: SpectralRules
  url: rules/cradlepoint-rules.yml
created: '2026-05-25'
description: Cradlepoint is a Boise, Idaho-based provider of cloud-managed wireless edge routers, 5G adapters, branch-in-a-box appliances, and the NetCloud platform for enterprise wireless WAN (LTE/5G), in-vehicle networks, branch connectivity, and IoT. Ericsson acquired Cradlepoint in 2020 (closed November 2020 for approximately US$1.1B) and Cradlepoint now operates as the core of Ericsson Enterprise Wireless Solutions, working alongside Ericsson Private 5G and the Ericsson NetCloud SASE offering. Cradlepoint exposes its NetCloud Manager (NCM) platform through a documented RESTful API — NCM API v2 (Swagger 1.2, paired X-CP-API-ID/X-CP-API-KEY + X-ECM-API-ID/X-ECM-API-KEY headers, base https://www.cradlepointecm.com/api/v2/) and a newer NCM API v3 (OpenAPI 3.0, bearer-token authentication) — plus a NetCloud Router SDK for on-router Python applications and webhook destinations for alert delivery. The developer area (developer.cradlepoint.com), customer support article base (customer.cradlepoint.com),
  and Ericsson Enterprise Wireless docs portal (docs.cradlepoint.com) host the Getting Started guides, API reference, sample collections, and Postman bundles.
examples:
- key_count: 11
  name: Cradlepoint Alert Webhook Example
  slug: cradlepoint-alert-webhook-example
- key_count: 2
  name: Cradlepoint List Routers Example
  slug: cradlepoint-list-routers-example
finops:
- has_sources: true
  method: generated
  name: Cradlepoint Finops
  primary_unit: ''
  service_category: Networking
  slug: cradlepoint-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cradlepoint.png
json_schemas:
- name: Cradlepoint NCM Alert
  property_count: 11
  slug: cradlepoint-alert
- name: Cradlepoint Router
  property_count: 16
  slug: cradlepoint-router
jsonld:
- class_count: 0
  name: Cradlepoint Context
  property_count: 4
  slug: cradlepoint-context
layout: provider
modified: '2026-05-25'
name: Cradlepoint
nav: Providers
network: true
overview: 'Cradlepoint publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Accounts API, AlertPushDestinations API, Alerts API, and 9 more. Tagged areas include Wireless WAN, 5G, LTE, Edge, and Branch Networking.


  The Cradlepoint catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Cradlepoint''s developer surface includes authentication, documentation, support, GitHub presence, engineering blog, product news, pricing, and 25 more developer resources.'
plans:
- name: Cradlepoint Plans Pricing
  plan_count: 5
  slug: cradlepoint-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Cradlepoint Rate Limits
  slug: cradlepoint-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cradlepoint — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: cradlepoint-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Cradlepoint API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 6
  slug: cradlepoint-rules
score:
  band: developing
  composite: 39.7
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
    base: 38.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.69
  coverage:
    artifact_dirs: 20
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 65.7
    developer_ergonomics: 51.2
    discoverability: 58.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 39.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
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
screenshot: https://apis.io/screenshots/cradlepoint/cradlepoint-2026-06-20T175202.png
security:
- kind: authentication
  name: Cradlepoint Authentication
  slug: cradlepoint-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Cradlepoint Domain Security
  slug: cradlepoint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cradlepoint Vulnerability Disclosure
  slug: cradlepoint-vulnerability-disclosure
  summary_line: no policy recorded
slug: cradlepoint
tags:
- Wireless WAN
- 5G
- LTE
- Edge
- Branch Networking
- SD-WAN
- SASE
- Router
- In-Vehicle
- IoT
- Cellular
- Private 5G
- Net Cloud
- Ericsson
website: https://cradlepoint.com
---
