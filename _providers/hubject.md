---
access_model:
  confidence: medium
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 4
  name: Hubject Agentic Access
  operation_count: 57
  slug: hubject-agentic-access
  summary_line: 57 operations · 40 acting · 4 human-in-the-loop
api_count: 3
apis:
- description: Open InterCharge Protocol (OICP) API for eRoaming services
  name: OICP eRoaming API
  slug: oicp-eroaming-api
- baseURL: https://service.hubject.com/api/oicp
  baseurl_source: declared
  description: Authentication endpoints to issue access token.
  name: Hubject Authentication API
  slug: hubject-authentication-api
- baseURL: https://service.hubject.com/api/oicp
  baseurl_source: declared
  description: The Cacerts API from Hubject, for cacerts.
  name: Hubject Cacerts API
  slug: hubject-cacerts-api
- baseURL: https://service.hubject.com/api/oicp
  baseurl_source: declared
  description: The Ccp API from Hubject, for ccp.
  name: Hubject Ccp API
  slug: hubject-ccp-api
- baseURL: https://service.hubject.com/api/oicp
  baseurl_source: declared
  description: internal identifier
  name: Hubject Contract Certificate Pool Controller API
  slug: hubject-contract-certificate-pool-controller-api
- baseURL: https://service.hubject.com/api/oicp
  baseurl_source: declared
  description: The Cps API from Hubject, for cps.
  name: Hubject Cps API
  slug: hubject-cps-api
- baseURL: https://service-qa.hubject.com/api/oicp
  baseurl_source: declared
  description: This service is only offered by Hubject. In addition to the online authorization service that requests customer authentication data on demand from the connected partner systems, Hubject offers the pos
  name: Hubject E Roaming Authentication Data API
  slug: hubject-eroamingauthenticationdata-api
- baseURL: https://service-qa.hubject.com/api/oicp
  baseurl_source: declared
  description: The service eRoamingAuthorization contains several different operations. It `MUST` be offered by Hubject and the partner systems.
  name: Hubject E Roaming Authorization API
  slug: hubject-eroamingauthorization-api
- baseURL: https://service-qa.hubject.com/api/oicp
  baseurl_source: declared
  description: The eRoamingChargingNotifications API from Hubject, for eroamingchargingnotifications.
  name: Hubject E Roaming Charging Notifications API
  slug: hubject-eroamingchargingnotifications-api
- baseURL: https://service-qa.hubject.com/api/oicp
  baseurl_source: declared
  description: Since OICP 2.2, HBS offers the possibility to flexibly or dynamically price Authorization services. The service mainly enables pushing (upload) and pulling (download) of pricing data to and from the H
  name: Hubject E Roaming Dynamic Pricing API
  slug: hubject-eroamingdynamicpricing-api
- baseURL: https://service-qa.hubject.com/api/oicp
  baseurl_source: declared
  description: Hubject offers the possibility to upload and download charging spot (EVSE) data and, thus, to exchange data between different partners. See apendix for a detailed business process diagram regarding th
  name: Hubject E Roaming Evse Data API
  slug: hubject-eroamingevsedata-api
- baseURL: https://service-qa.hubject.com/api/oicp
  baseurl_source: declared
  description: Hubject offers the possibility to upload and download dynamic charging spot (EVSE) status information and thus to exchange the data between different partners. The eRoamingEvseStatus service offers tw
  name: Hubject E Roaming Evse Status API
  slug: hubject-eroamingevsestatus-api
- baseURL: https://service-qa.hubject.com/api/oicp
  baseurl_source: declared
  description: The service eRoamingReservation contains two operations. It `MUST` be offered by Hubject and MAY be offered by CPO partner systems. The Service `MUST` be enabled by Hubject for the CPO. If the chargin
  name: Hubject E Roaming Reservation API
  slug: hubject-eroamingreservation-api
- baseURL: https://service.hubject.com/api/oicp
  baseurl_source: declared
  description: The Evsenetwork API from Hubject, for evsenetwork.
  name: Hubject Evsenetwork API
  slug: hubject-evsenetwork-api
- baseURL: https://service.hubject.com/api/oicp
  baseurl_source: declared
  description: API relevant for Mobility Operators
  name: Hubject MO API
  slug: hubject-mo-api
- baseURL: https://service.hubject.com/api/oicp
  baseurl_source: declared
  description: Electric Vehicle Manufacturer
  name: Hubject OEM API
  slug: hubject-oem-api
- baseURL: https://service.hubject.com/api/oicp
  baseurl_source: declared
  description: The Partner API from Hubject, for partner.
  name: Hubject Partner API
  slug: hubject-partner-api
- baseURL: https://service.hubject.com/api/oicp
  baseurl_source: declared
  description: The Premium API from Hubject, for premium.
  name: Hubject Premium API
  slug: hubject-premium-api
- baseURL: https://service.hubject.com/api/oicp
  baseurl_source: declared
  description: The Root API from Hubject, for root.
  name: Hubject Root API
  slug: hubject-root-api
- baseURL: https://service.hubject.com/api/oicp
  baseurl_source: declared
  description: The Webhook API from Hubject, for webhook.
  name: Hubject Webhook API
  slug: hubject-webhook-api
- baseURL: https://service.hubject.com/api/oicp
  baseurl_source: declared
  description: The .well Known API from Hubject, for .well known.
  name: Hubject .well Known API
  slug: hubject-well-known-api
artifact_total: 43
asyncapis:
- description: ''
  name: Hubject Webhooks
  slug: hubject-webhooks
common:
- group: other
  href: https://artifacts.apis.io/hubject/capabilities/hubject-capability-edges.yml
  title: Hubject Business Capability Map
  type: CapabilityMap
  url: capabilities/hubject-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.hubject.com/
- group: commercial
  href: https://artifacts.apis.io/hubject/plans/hubject-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hubject-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/hubject/hosts/hubject-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hubject-hosts.yml
- group: other
  href: https://artifacts.apis.io/hubject/vendors/hubject-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hubject-vendors.yml
- group: build
  href: https://artifacts.apis.io/hubject/packages/hubject-packages.yml
  title: ''
  type: SDKs
  url: packages/hubject-packages.yml
- group: build
  href: https://artifacts.apis.io/hubject/packages/hubject-packages.yml
  title: ''
  type: Packages
  url: packages/hubject-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.hubject.com/company/newsroom
- group: auth
  href: https://artifacts.apis.io/hubject/security/hubject-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hubject-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hubject.com
- group: operate
  title: ''
  type: Support
  url: https://support.hubject.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.hubject.com/newsroom
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hubject.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hubject.com/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hubject.com/imprint
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hubject
- group: other
  href: https://artifacts.apis.io/hubject/privacy/hubject-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hubject-privacy-policy.yml
created: '2026-10-14'
description: Hubject provides the world’s largest international eRoaming network for electric vehicle charging, connecting charge point operators, eMobility service providers and vehicle manufacturers across borders. Their intercharge platform enables seamless access to charging infrastructure, supporting plug‑and‑charge, settlement, analytics and certification services for a global EV ecosystem.
finops:
- has_sources: true
  method: derived
  name: Hubject Finops
  primary_unit: ''
  service_category: ''
  slug: hubject-finops
  template: true
image: https://cdn.prod.website-files.com/602cf2b08109ccbc93d7f9ed/605b6eb0adff115b326d5c57_OpenGraph%20Hubject%20Image.png
json_schemas:
- name: eRoamingAuthorizationStart
  property_count: 7
  slug: hubject-e-roaming-authorization-start
- name: eRoamingChargeDetailRecord
  property_count: 18
  slug: hubject-e-roaming-charge-detail-record
- name: eRoamingChargeDetailRecords
  property_count: 11
  slug: hubject-e-roaming-charge-detail-records
- name: eRoamingChargingNotificationEnd
  property_count: 17
  slug: hubject-e-roaming-charging-notification-end
- name: eRoamingChargingNotificationError
  property_count: 9
  slug: hubject-e-roaming-charging-notification-error
- name: eRoamingChargingNotificationProgress
  property_count: 15
  slug: hubject-e-roaming-charging-notification-progress
- name: eRoamingPullEVSEData
  property_count: 12
  slug: hubject-e-roaming-pull-evsedata
- name: eRoamingPushEvseData
  property_count: 2
  slug: hubject-e-roaming-push-evse-data
- name: GetSignedContractDataRequest
  property_count: 3
  slug: hubject-get-signed-contract-data-request
- name: GetSignedContractDataResponse
  property_count: 1
  slug: hubject-get-signed-contract-data-response
- name: LookupContractResponse
  property_count: 1
  slug: hubject-lookup-contract-response
- name: ProvideSignedContractDataResponse
  property_count: 3
  slug: hubject-provide-contract-data-response
- name: SignedContractData
  property_count: 6
  slug: hubject-signed-contract-data-request
jsonld:
- class_count: 85
  name: Hubject Context
  property_count: 205
  slug: hubject-context
layout: provider
modified: '2026-10-14'
name: Hubject
nav: Providers
network: true
overview: 'Hubject publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Authentication API, Cacerts API, Ccp API, and 18 more. Tagged areas include Company, E-Mobility, EV Charging, and Interoperability.


  The Hubject catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Hubject''s developer surface includes support, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Hubject Plans Pricing
  plan_count: 5
  slug: hubject-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Hubject API Rules
  rule_count: 9
  severity_counts:
    error: 4
    hint: 0
    info: 4
    warn: 1
  slug: hubject-rules
scopes:
- name: Hubject Scopes
  scope_count: 0
  slug: hubject-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 13.2
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 40.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.05
  coverage:
    artifact_dirs: 33
    catalog_earned: 62.5
    catalog_earned_first_party: 12.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 64.1
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 44.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 36.8
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/hubject/hubject-2026-11-03T133528.png
security:
- kind: authentication
  name: Hubject Authentication
  slug: hubject-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Hubject Domain Security
  slug: hubject-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hubject
tags:
- Company
- E-Mobility
- EV Charging
- Interoperability
website: https://www.hubject.com
---
