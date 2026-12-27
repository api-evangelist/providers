---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 0.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Getaround Agentic Access
  operation_count: 22
  slug: getaround-agentic-access
  summary_line: 22 operations · 3 acting
api_count: 1
apis:
- description: Native iOS (Objective-C) SDK for the Getaround Connect smart-lock hardware fitted to shared vehicles - discovers nearby Connect devices over Bluetooth LE and issues lock/unlock commands via BlueforceC
  name: Getaround Connect Blueforce SDK
  provenance: modeled
  slug: getaround-connect-blueforce-sdk
- baseURL: https://api-eu.getaround.com/owner/v1
  baseurl_source: declared
  description: Cars
  name: Getaround Cars API
  slug: getaround-cars-api
- baseURL: https://api-eu.getaround.com/owner/v1
  baseurl_source: declared
  description: Checkout - data from the end of the rental
  name: Getaround Checkouts API
  slug: getaround-checkouts-api
- baseURL: https://api-eu.getaround.com/owner/v1
  baseurl_source: declared
  description: Owner to driver invoicing data
  name: Getaround Driver Invoicing Data API
  slug: getaround-driverinvoicingdata-api
- baseURL: https://api-eu.getaround.com/owner/v1
  baseurl_source: declared
  description: Invoices
  name: Getaround Invoices API
  slug: getaround-invoices-api
- baseURL: https://api-eu.getaround.com/owner/v1
  baseurl_source: declared
  description: The messages endpoints will allow you to send and read rentals messages
  name: Getaround Messages API
  slug: getaround-messages-api
- baseURL: https://api-eu.getaround.com/owner/v1
  baseurl_source: declared
  description: Payouts received on your bank account
  name: Getaround Payouts API
  slug: getaround-payouts-api
- baseURL: https://api-eu.getaround.com/owner/v1
  baseurl_source: declared
  description: Car rentals
  name: Getaround Rentals API
  slug: getaround-rentals-api
- baseURL: https://api-eu.getaround.com/owner/v1
  baseurl_source: declared
  description: Car unavailabilities
  name: Getaround Unavailabilities API
  slug: getaround-unavailabilities-api
- baseURL: https://api-eu.getaround.com/owner/v1
  baseurl_source: declared
  description: User operations
  name: Getaround Users API
  slug: getaround-users-api
- baseURL: https://api-eu.getaround.com/owner/v1
  baseurl_source: declared
  description: Checkin - data from the start of the rental
  name: Getaround Check Ins API
  slug: getaround-check-ins-api
artifact_total: 29
asyncapis:
- description: ''
  name: Getaround Webhooks
  slug: getaround-webhooks
common:
- group: build
  href: https://artifacts.apis.io/getaround/packages/getaround-packages.yml
  title: ''
  type: SDKs
  url: packages/getaround-packages.yml
- group: build
  href: https://artifacts.apis.io/getaround/packages/getaround-packages.yml
  title: ''
  type: Packages
  url: packages/getaround-packages.yml
- group: agent
  href: https://artifacts.apis.io/getaround/agentic-access/getaround-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getaround-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/getaround/rules/getaround-rules.yml
  title: ''
  type: Spectral
  url: rules/getaround-rules.yml
- group: design
  href: https://artifacts.apis.io/getaround/json-ld/getaround-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getaround-context.jsonld
- group: design
  href: https://artifacts.apis.io/getaround/vocabulary/getaround-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getaround-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getaround/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getaround/asyncapi/getaround-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/getaround-webhooks.yml
- group: design
  href: https://artifacts.apis.io/getaround/data-model/getaround-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getaround-data-model.yml
- group: auth
  href: https://artifacts.apis.io/getaround/security/getaround-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/getaround-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/getaround/errors/getaround-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getaround-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getaround/conformance/getaround-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getaround-conformance.yml
- group: auth
  href: https://artifacts.apis.io/getaround/well-known/getaround-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getaround-security.txt
- group: agent
  href: https://artifacts.apis.io/getaround/well-known/getaround-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getaround-well-known.yml
- group: other
  href: https://artifacts.apis.io/getaround/hosts/getaround-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getaround-hosts.yml
- group: build
  href: https://artifacts.apis.io/getaround/integrations/getaround-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/getaround-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/getaround/vendors/getaround-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getaround-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://getaround.com/trust
- group: start
  title: ''
  type: Login
  url: https://getaround.com/login
- group: other
  title: ''
  type: Leadership
  url: https://getaround.com/team
- group: auth
  href: https://artifacts.apis.io/getaround/authentication/getaround-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getaround-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getaround/security/getaround-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getaround-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getaround/security/getaround-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getaround-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Getaround
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getaround
- group: company
  title: ''
  type: Website
  url: https://getaround.com
- group: docs
  title: ''
  type: Documentation
  url: https://getaround.com/docs/api/owner/v1
- group: company
  title: ''
  type: Blog
  url: https://getaround.com/blog/feed
- group: other
  title: ''
  type: Company
  url: https://getaround.com/about-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.getaround.com
- group: company
  title: ''
  type: Press
  url: https://getaround.com/press
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.getaround.com
- group: company
  title: ''
  type: Careers
  url: https://getaround.com/careers
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Getaround
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Getaround
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Getaround
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/getaround
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Getaround
created: '2026-07-03'
description: Getaround was a peer-to-peer and connected car-sharing marketplace (merged with France's Drivy in 2019) that let owners list personal or fleet vehicles fitted with Getaround Connect - a BLE/telematics smart-lock kit - for keyless, app-based rental. Getaround historically ran a documented Owner API and webhook program for fleet-management partners (CarSync, FleetWire, Invers Fleet Hawk) plus a native Connect Blueforce BLE SDK for lock/unlock. OPERATING STATUS (as of 2026-07-03) - the company is winding down - it shut down U.S. operations (including its HyreCar subsidiary) in February 2025, sold its European car-sharing business to Denmark's GoMore ApS effective April 30, 2026, and Getaround Inc.'s board voted June 5, 2026 to pursue formal Delaware dissolution and liquidation (stockholder vote July 29, 2026, no distribution expected). The api.getaround.com API host no longer resolves and its owner API documentation page is now empty, so the API described here is historical/discontinued
  rather than currently operable.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/getaround.png
json_schemas:
- name: car
  property_count: 7
  slug: getaround-car
- name: checkin
  property_count: 5
  slug: getaround-checkin
- name: checkins_index
  property_count: 0
  slug: getaround-checkins-index
- name: driver_invoicing_data
  property_count: 24
  slug: getaround-driver-invoicing-data
- name: invoice
  property_count: 9
  slug: getaround-invoice
- name: payout
  property_count: 6
  slug: getaround-payout
- name: rental
  property_count: 8
  slug: getaround-rental
- name: unavailabilities_index
  property_count: 0
  slug: getaround-unavailabilities-index
- name: user
  property_count: 13
  slug: getaround-user
jsonld:
- class_count: 11
  name: Getaround Context
  property_count: 67
  slug: getaround-context
layout: provider
modified: '2026-08-08'
name: Getaround
nav: Providers
network: true
overview: 'Getaround publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Cars API, Checkouts API, Driver Invoicing Data API, and 8 more. Tagged areas include Car Sharing, Mobility, Connected Vehicles, Fleet Management, and Peer-to-Peer.


  The Getaround catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Getaround''s developer surface includes authentication, documentation, engineering blog, and 35 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Getaround API Rules
  rule_count: 65
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 7
  slug: getaround-rules
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getaround/getaround-2026-07-25T215717.png
security:
- kind: authentication
  name: Getaround Authentication
  slug: getaround-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Getaround Domain Security
  slug: getaround-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Getaround Vulnerability Disclosure
  slug: getaround-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: getaround-manage-unavailabilities
  slug: getaround-manage-unavailabilities
  url: https://artifacts.apis.io/getaround/skills/getaround-manage-unavailabilities.md
- name: getaround-send-rental-message
  slug: getaround-send-rental-message
  url: https://artifacts.apis.io/getaround/skills/getaround-send-rental-message.md
slug: getaround
tags:
- Car Sharing
- Mobility
- Connected Vehicles
- Fleet Management
- Peer-to-Peer
- Discontinued
- Defunct
website: https://getaround.com
---
