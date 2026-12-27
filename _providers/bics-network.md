---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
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
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 7
  name: BICS Agentic Access
  operation_count: 76
  slug: bics-network-agentic-access
  summary_line: 76 operations · 38 acting · 7 human-in-the-loop
api_count: 8
apis:
- description: Phone number verification and mobile authentication for anti-fraud, KYC and onboarding - validating that a mobile number is real, active, and controlled by the user, including OTP-based flows. Markete
  name: BICS Number Verification API
  provenance: modeled
  slug: bics-number-verification-api
- description: Network-signal services for fraud prevention and mobile identity - HLR and reachability lookup (operator, ported status, active/blocked SIM state), SIM-swap detection, and device-location signals used
  name: BICS Fraud Prevention and Reachability API
  provenance: modeled
  slug: bics-fraud-prevention-reachability-api
- baseURL: https://api.bics.com/mynumbers-address-management/v1
  baseurl_source: contract
  description: Manage your addresses
  name: BICS Address Management API
  slug: bics-network-address-management-api
- baseURL: https://api.bics.com/mynumbers-cdr/v1
  baseurl_source: contract
  description: The following methods allows you to request your Call Detail Records (CDRs), request the status of your requests and download your CDRs. The CDRs are available for both Inbound and Outbound calls term
  name: BICS CDR API
  slug: bics-network-cdr-api
- baseURL: https://api.bics.com/connect/v1
  baseurl_source: contract
  description: The Connections Management API from BICS — 3 operation(s) for connections management.
  name: BICS Connections Management API
  slug: bics-network-connections-management-api
- baseURL: https://api.bics.com/sms/v3
  baseurl_source: declared
  description: The Conversions API from BICS — 1 operation(s) for conversions.
  name: BICS Conversions API
  slug: bics-network-conversions-api
- baseURL: https://api.bics.com/sms/v3
  baseurl_source: declared
  description: The Conversionsinfos API from BICS — 1 operation(s) for conversionsinfos.
  name: BICS Conversionsinfos API
  slug: bics-network-conversionsinfos-api
- baseURL: https://api.bics.com/mynumbers-disconnection/v1
  baseurl_source: contract
  description: Manage your disconnection order
  name: BICS Disconnection Services API
  slug: bics-network-disconnection-services-api
- baseURL: https://api.bics.com/mynumbers-address-management/v1
  baseurl_source: contract
  description: The Document Management API from BICS — 1 operation(s) for document management.
  name: BICS Document Management API
  slug: bics-network-document-management-api
- baseURL: https://api.bics.com/mynumbers-emergency-services/v1
  baseurl_source: contract
  description: Manage your emergency services request
  name: BICS Emergency Services API
  slug: bics-network-emergency-services-api
- baseURL: https://api.bics.com/sms/v3
  baseurl_source: declared
  description: The Inbound API from BICS — 2 operation(s) for inbound.
  name: BICS Inbound API
  slug: bics-network-inbound-api
- baseURL: https://api.bics.com/connect/v1
  baseurl_source: contract
  description: The Interconnects List API from BICS — 1 operation(s) for interconnects list.
  name: BICS Interconnects List API
  slug: bics-network-interconnects-list-api
- baseURL: https://api.bics.com/mynumbers-number/v1
  baseurl_source: contract
  description: Query the numbers you have bought over time.
  name: BICS Inventory API
  slug: bics-network-inventory-api
- baseURL: https://api.bics.com/mynumbers-number/v1
  baseurl_source: contract
  description: The number API from BICS — 1 operation(s) for number.
  name: BICS Number API
  slug: bics-network-number-api
- baseURL: https://api.bics.com/mynumbers-number/v1
  baseurl_source: contract
  description: Purchase a number from the stock.
  name: BICS Order API
  slug: bics-network-order-api
- baseURL: https://api.bics.com/sms/v3
  baseurl_source: declared
  description: The Outbound API from BICS — 3 operation(s) for outbound.
  name: BICS Outbound API
  slug: bics-network-outbound-api
- baseURL: https://api.bics.com/mynumbers-porting/v1
  baseurl_source: contract
  description: The porting API from BICS — 4 operation(s) for porting.
  name: BICS Porting API
  slug: bics-network-porting-api
- baseURL: https://api.bics.com/mynumbers-porting/v1
  baseurl_source: contract
  description: Recive porting specification
  name: BICS Porting Specification API
  slug: bics-network-porting-specification-api
- baseURL: https://api.bics.com/mynumbers-number/v1
  baseurl_source: contract
  description: Query your pricelist.
  name: BICS Pricelist API
  slug: bics-network-pricelist-api
- baseURL: https://api.bics.com/mynumbers-number/v1
  baseurl_source: contract
  description: Query BICS reference data.
  name: BICS Reference API
  slug: bics-network-reference-api
- baseURL: https://api.bics.com/connect/v1
  baseurl_source: contract
  description: The Reference Data API from BICS — 1 operation(s) for reference data.
  name: BICS Reference Data API
  slug: bics-network-reference-data-api
- baseURL: https://api.bics.com/mynumbers-number/v1
  baseurl_source: contract
  description: Modify routing details for customer numbers.
  name: BICS Routing API
  slug: bics-network-routing-api
- baseURL: https://api.bics.com/mynumbers-number/v1
  baseurl_source: contract
  description: The specification API from BICS — 1 operation(s) for specification.
  name: BICS Specification API
  slug: bics-network-specification-api
- baseURL: https://api.bics.com/mynumbers-number/v1
  baseurl_source: contract
  description: Query the available stock.
  name: BICS Stock API
  slug: bics-network-stock-api
artifact_total: 53
collections:
- collection_type: open
  name: connect Address Management API
  slug: open-bics-network-address-management-api
- collection_type: open
  name: connect Address Management CDR API
  slug: open-bics-network-cdr-api
- collection_type: open
  name: connect Address Management Connections Management API
  slug: open-bics-network-connections-management-api
- collection_type: open
  name: connect Address Management Conversions API
  slug: open-bics-network-conversions-api
- collection_type: open
  name: connect Address Management Conversionsinfos API
  slug: open-bics-network-conversionsinfos-api
- collection_type: open
  name: connect Address Management Disconnection Services API
  slug: open-bics-network-disconnection-services-api
- collection_type: open
  name: connect Address Management Document Management API
  slug: open-bics-network-document-management-api
- collection_type: open
  name: connect Address Management Emergency Services API
  slug: open-bics-network-emergency-services-api
- collection_type: open
  name: connect Address Management Inbound API
  slug: open-bics-network-inbound-api
- collection_type: open
  name: connect Address Management Interconnects List API
  slug: open-bics-network-interconnects-list-api
- collection_type: open
  name: connect Address Management inventory API
  slug: open-bics-network-inventory-api
- collection_type: open
  name: connect Address Management number API
  slug: open-bics-network-number-api
- collection_type: open
  name: connect Address Management order API
  slug: open-bics-network-order-api
- collection_type: open
  name: connect Address Management Outbound API
  slug: open-bics-network-outbound-api
- collection_type: open
  name: connect Address Management porting API
  slug: open-bics-network-porting-api
- collection_type: open
  name: connect Address Management Porting Specification API
  slug: open-bics-network-porting-specification-api
- collection_type: open
  name: connect Address Management pricelist API
  slug: open-bics-network-pricelist-api
- collection_type: open
  name: connect Address Management reference API
  slug: open-bics-network-reference-api
- collection_type: open
  name: connect Address Management Reference Data API
  slug: open-bics-network-reference-data-api
- collection_type: open
  name: connect Address Management routing API
  slug: open-bics-network-routing-api
- collection_type: open
  name: connect Address Management specification API
  slug: open-bics-network-specification-api
- collection_type: open
  name: connect Address Management stock API
  slug: open-bics-network-stock-api
common:
- group: auth
  href: https://artifacts.apis.io/bics-network/security/bics-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bics-network-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.bics.com/blogs/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.bics.com/feed/
- group: other
  href: https://artifacts.apis.io/bics-network/capabilities/bics-network-capability-edges.yml
  title: BICS Business Capability Map
  type: CapabilityMap
  url: capabilities/bics-network-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bics-network/agentic-access/bics-network-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bics-network-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bics-network/authentication/bics-network-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bics-network-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bics
- group: company
  title: ''
  type: Website
  url: https://www.bics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bics.com/portal/apis
- group: commercial
  href: https://artifacts.apis.io/bics-network/plans/bics-network-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bics-network-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bics-network/rate-limits/bics-network-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bics-network-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bics-network/finops/bics-network-finops.yml
  title: ''
  type: FinOps
  url: finops/bics-network-finops.yml
created: '2026-07-11'
description: BICS is an international communications enabler and wholesale carrier, part of Proximus Global (alongside Telesign and Route Mobile). Its developer portal exposes OAuth2-secured REST APIs at api.bics.com for A2P SMS and OTP delivery, global number provisioning and portability (MyNumbers), call detail records, emergency services, and carrier-grade cloud connectivity. BICS also offers mobile identity capabilities - phone number verification, HLR/reachability lookup, SIM-swap detection and device-location signals for anti-fraud and KYC - as partner and carrier contract products across the Proximus Global network rather than as self-serve endpoints.
finops:
- has_sources: false
  method: generated
  name: BICS Finops
  primary_unit: ''
  service_category: ''
  slug: bics-network-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bics-network.png
layout: provider
modified: '2026-10-06'
name: BICS
nav: Providers
network: true
overview: 'BICS publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Address Management API, CDR API, Connections Management API, and 21 more. Tagged areas include Number Verification, Telecommunications, Mobile Identity, Fraud Prevention, and Device Location.


  The BICS catalog on APIs.io includes 1 Spectral governance ruleset.


  BICS''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: BICS Plans Pricing
  plan_count: 0
  slug: bics-network-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: BICS Rate Limits
  slug: bics-network-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: BICS API Rules
  rule_count: 50
  severity_counts:
    error: 34
    hint: 0
    info: 4
    warn: 12
  slug: bics-network-rules
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 20.4
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 25.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.03
  coverage:
    artifact_dirs: 18
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 52.1
    developer_ergonomics: 23.3
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/bics-network/bics-network-2026-07-25T202908.png
security:
- kind: authentication
  name: BICS Authentication
  slug: bics-network-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: BICS Domain Security
  slug: bics-network-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bics-network
tags:
- Number Verification
- Telecommunications
- Mobile Identity
- Fraud Prevention
- Device Location
- OTP
- SMS
- Numbering
- Number Portability
- Carrier
- CPaaS
website: https://www.bics.com/
---
