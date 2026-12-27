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
    event_surface_described: false
    idempotency: false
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
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Orange Agentic Access
  operation_count: 2
  slug: orange-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: Verifies phone numbers in real time against the operator network for identity confirmation, fraud prevention, and frictionless authentication.
  name: Number Verification API
  slug: number-verification
- description: Detects recent SIM card changes for a given mobile number to help prevent account takeover and fraud.
  name: SIM Swap API
  slug: sim-swap
- description: Conducts know-your-customer matching against operator-held subscriber data to validate identities during onboarding.
  name: KYC Match API
  slug: kyc-match
- description: Identifies recent changes of the device associated with a mobile number to flag potential fraud and verify continuity of identity.
  name: Device Swap API
  slug: device-swap
- description: Identity verification suite including Live Identity Captcha and Live Identity Verify for confirming a real, present user.
  name: Live Identity API
  slug: live-identity
- description: A portfolio of messaging APIs including SMS Middle East and Africa, Messaging Pro Cameroon, Voice as a Service, Business Talk, and Contact Everyone for enterprise and regional communications.
  name: Messaging APIs
  slug: messaging
- description: Device Location Retrieval and Device Location Verification APIs that obtain or confirm a device's geographic position from the network.
  name: Device Location APIs
  slug: device-location
- description: Establishes geographic boundary alerts based on real-time device location served by the operator network.
  name: Geofencing API
  slug: geofencing
- description: Network insight APIs including Population Density Data, Quality of Service on Demand, Device Reachability Status, and Device Roaming Status.
  name: Network Dynamics APIs
  slug: network-dynamics
- description: Mobile payment platform API enabling developers to integrate Orange Money wallet transactions, transfers, and payments.
  name: Orange Money API
  slug: orange-money
- description: Direct carrier billing API allowing customers to charge purchases to their Orange mobile bill.
  name: Pay with Orange Bill API
  slug: pay-with-orange-bill
- description: A set of cloud and connectivity APIs including Cloud Avenue, Evolution Platform, EVPL Online, and Content Delivery Boost.
  name: Cloud Connectivity APIs
  slug: cloud-connectivity
- description: SIM management and device monitoring for IoT deployments across Orange's global cellular footprint.
  name: IoT Managed Global Connectivity API
  slug: iot
- baseURL: https://api.orange.com/camara/number-verification/v2
  baseurl_source: spec
  description: The Device Phone Number API from Orange — 1 operation(s) for device phone number.
  name: Orange Device Phone Number API
  slug: orange-device-phone-number-api
- baseURL: https://api.orange.com/camara/number-verification/v2
  baseurl_source: spec
  description: The Verify API from Orange — 1 operation(s) for verify.
  name: Orange Verify API
  slug: orange-verify-api
artifact_total: 26
collections:
- collection_type: open
  name: Orange Number Verification Device Phone Number API
  slug: open-orange-device-phone-number-api
- collection_type: open
  name: Orange Number Verification Device Phone Number Verify API
  slug: open-orange-verify-api
- collection_type: open
  name: Orange Number Verification API
  slug: open-orange
common:
- group: commercial
  href: https://artifacts.apis.io/orange/plans/orange-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orange-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/orange/rate-limits/orange-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/orange-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/orange/finops/orange-finops.yml
  title: ''
  type: FinOps
  url: finops/orange-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.orange.com/blog/
- group: other
  href: https://artifacts.apis.io/orange/capabilities/orange-capability-edges.yml
  title: Orange Business Capability Map
  type: CapabilityMap
  url: capabilities/orange-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/orange/agentic-access/orange-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orange-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/orange/security/orange-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/orange-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/orange/security/orange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orange-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/orange/authentication/orange-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orange-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Orange-OpenSource
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/orange
- group: start
  title: ''
  type: Portal
  url: https://developer.orange.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.orange.com/apis/
- group: start
  title: ''
  type: Signup
  url: https://developer.orange.com/user/register
- group: start
  title: ''
  type: Login
  url: https://developer.orange.com/user/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.orange.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.orange.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://developer.orange.com/forum
- group: company
  title: ''
  type: Website
  url: https://www.orange.com/
created: '2025-02-09'
description: Orange Developer offers a portfolio of network, communication, identity, location, payment, IoT, and cloud APIs that allow developers to build new customer experiences powered by programmable networks and Orange's telecom infrastructure across Europe, the Middle East, and Africa.
finops:
- has_sources: false
  method: generated
  name: Orange Finops
  primary_unit: request
  service_category: API
  slug: orange-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/orange.png
layout: provider
modified: '2026-10-06'
name: Orange
nav: Providers
network: true
overview: 'Orange publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Device Phone Number API, Verify API, and 13 more. Tagged areas include Networks, Telecommunications, Identity, Messaging, and Location.


  The Orange catalog on APIs.io includes 1 Spectral governance ruleset.


  Orange''s developer surface includes engineering blog, authentication, developer portal, documentation, signup flow, support, and 13 more developer resources.'
plans:
- name: Orange Plans Pricing
  plan_count: 3
  slug: orange-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Orange Rate Limits
  slug: orange-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Orange API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: orange-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 20.4
      score: 16.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.45
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 55.3
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 21.4
  previous_composite: 33.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/orange/orange-2026-06-20T191151.png
security:
- kind: authentication
  name: Orange Authentication
  slug: orange-authentication
  summary_line: openIdConnect · 1 scheme
- kind: domain-security
  name: Orange Domain Security
  slug: orange-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Orange Vulnerability Disclosure
  slug: orange-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: orange
tags:
- Networks
- Telecommunications
- Identity
- Messaging
- Location
- Payments
- IoT
website: https://www.orange.com/
---
