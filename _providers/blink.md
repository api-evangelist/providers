---
access_model:
  confidence: high
  gated: partner
  gated_source: []
  label: By arrangement with Blink support (OCPI partner access)
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - https://api.blinknetwork.com/map/v1/locations
  - https://blinkcharging.com/en-gb/getintouch/blink-open-data-request
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Blink Charging Agentic Access
  operation_count: 3
  slug: blink-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://api.blinknetwork.com/map/v1
  baseurl_source: declared
  description: 'Geo-radius search for Blink charging station locations. Unavailable: the BlinkMap endpoint answers HTTP 503 and directs integrators to Blink support for OCPI access, by arrangement rather than with a '
  name: Blink Charging Locations API
  provenance: modeled
  slug: blink-locations-api
- baseURL: https://api.blinknetwork.com/map/v1
  baseurl_source: declared
  description: 'Name-based search for Blink charging station locations. Unavailable: the BlinkMap endpoint answers HTTP 503 and directs integrators to Blink support for OCPI access, by arrangement rather than with a '
  name: Blink Charging Search API
  provenance: modeled
  slug: blink-search-api
- baseURL: https://api.blinknetwork.com/map/v1
  baseurl_source: declared
  description: 'Live status lookup for a single Blink charging location. Unavailable: the BlinkMap endpoint answers HTTP 503 and directs integrators to Blink support for OCPI access, by arrangement rather than with a'
  name: Blink Charging Status API
  provenance: modeled
  slug: blink-status-api
artifact_total: 15
collections:
- collection_type: open
  name: Blink Charging & Status API (BlinkMap API) Locations API
  slug: open-blink-locations-api
- collection_type: open
  name: Blink Charging & Status API (BlinkMap API) Locations Search API
  slug: open-blink-search-api
- collection_type: open
  name: Blink Charging & API (BlinkMap API) Locations Status API
  slug: open-blink-status-api
common:
- group: design
  href: https://artifacts.apis.io/blink/conventions/blink-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blink-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.blinkcharging.com/
- group: design
  href: https://artifacts.apis.io/blink/lifecycle/blink-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blink-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/blink/well-known/blink-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blink-well-known.yml
- group: operate
  title: ''
  type: FAQ
  url: https://blinkcharging.com/resources/guides/ev-driver-faq
- group: design
  href: https://artifacts.apis.io/blink/rules/blink-rules.yml
  title: ''
  type: Spectral
  url: rules/blink-rules.yml
- group: design
  href: https://artifacts.apis.io/blink/json-ld/blink-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blink-context.jsonld
- group: design
  href: https://artifacts.apis.io/blink/vocabulary/blink-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blink-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/blink/data-model/blink-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blink-data-model.yml
- group: design
  href: https://artifacts.apis.io/blink/errors/blink-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blink-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blink/conformance/blink-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blink-conformance.yml
- group: other
  href: https://artifacts.apis.io/blink/hosts/blink-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/blink-hosts.yml
- group: build
  href: https://artifacts.apis.io/blink/integrations/blink-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/blink-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/blink/vendors/blink-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/blink-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blinkcharging.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blinkcharging.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/blink/security/blink-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/blink-trust-center.yml
- group: other
  href: https://artifacts.apis.io/blink/capabilities/blink-capability-edges.yml
  title: Blink Charging Business Capability Map
  type: X-CapabilityMap
  url: capabilities/blink-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/blink/agentic-access/blink-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blink-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/blink/security/blink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blink-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/blink/authentication/blink-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blink-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/blinkcharging
- group: company
  title: ''
  type: Website
  url: https://blinkcharging.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blinkcharging
- group: operate
  title: ''
  type: Support
  url: https://blinkcharging.com/getintouch
- group: other
  title: Blink Charging UK open data request
  type: OpenData
  url: https://blinkcharging.com/en-gb/getintouch/blink-open-data-request
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.blinkcharging.com/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://blinkcharging.com/legal/privacy-policy
- group: company
  title: ''
  type: News
  url: https://blinkcharging.com/news/blink-and-presto-announce-strategic-collaboration-to-provide-advanced-tools-for-ev-fleet-charging
- group: company
  title: ''
  type: News
  url: https://blinkcharging.com/news/hubject-teams-with-blink-charging-to-further-expand-intercharge-network-across-north-america
- group: company
  title: ''
  type: Blog
  url: https://blinkcharging.com/blog
created: '2026-07-03'
description: 'Blink Charging Co. (Nasdaq BLNK) operates the Blink Network of Level 2 and DC Fast electric vehicle chargers across North America and Europe, alongside brands acquired via SemaConnect, Blue Corner, BlueLA, and Envoy. Its chargers are OCPP certified, and it announced a 2025 integration with Hubject''s intercharge eRoaming platform as a charge point operator using OCPI. There is no self-serve developer API. The former BlinkMap API for station locations and live status is unavailable: its endpoints answer HTTP 503 and direct integrators to Blink support for OCPI access, and its developer page no longer connects. Station data is available by arrangement with Blink support, and Blink Charging UK accepts open data requests through a form, reviews them, and supplies the data in API format.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blink.png
json_schemas:
- name: Location
  property_count: 11
  slug: blink-location
jsonld:
- class_count: 1
  name: Blink Context
  property_count: 11
  slug: blink-context
layout: provider
modified: '2026-12-24'
name: Blink Charging
nav: Providers
network: true
overview: 'Blink Charging publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Locations API, Search API, and Status API. Tagged areas include EV Charging, Electric Vehicles, Charging Stations, OCPI, and OCPP.


  The Blink Charging catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Blink Charging''s developer surface includes FAQ, authentication, support, product news, engineering blog, and 26 more developer resources.'
plans:
- name: Blink Charging Plans Pricing
  plan_count: 0
  slug: blink-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Blink Charging Rate Limits
  slug: blink-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Blink Charging API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: blink-rules
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 20.4
      score: 27.3
      weight: 0.15
    base: 22.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.24
  coverage:
    artifact_dirs: 28
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.2
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 9.9
    developer_ergonomics: 18.6
    discoverability: 67.9
    operational_transparency: 4.8
  previous_composite: 21.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/blink/blink-2026-07-25T203318.png
security:
- kind: authentication
  name: Blink Charging Authentication
  slug: blink-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Blink Charging Domain Security
  slug: blink-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Blink Charging Trust Center
  slug: blink-trust-center
  summary_line: ISO 27001:2022, Cyber Essentials, PCI DSS v4.0.1
slug: blink
tags:
- EV Charging
- Electric Vehicles
- Charging Stations
- OCPI
- OCPP
- Fleet Management
- Roaming
- DC Fast Charging
website: https://blinkcharging.com
---
