---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://prd.kr-ccapi.kia.com
  baseurl_source: declared
  description: The 계정 API API from Kia — 3 operation(s) for 계정 api.
  name: Kia 계정 API
  phrasing_intents:
  - id: account_authorize
    intent: Start the OAuth login flow
    question: How do I get an authorization code to connect a Kia account?
  - id: account_profile
    intent: Get the connected car user's profile
    question: What profile information is available for the connected car user?
  - id: account_token
    intent: Issue, refresh or revoke a user token
    question: How do I exchange an authorization code for an access token?
  phrasing_ops: 3
  slug: kia-api-api
- baseURL: https://prd.kr-ccapi.kia.com
  baseurl_source: declared
  conformant_ops: 1
  description: The 개인정보 제공 동의 및 철회 API from Kia — 15 operation(s) for 개인정보 제공 동의 및 철회.
  name: Kia 개인정보 제공 동의 및 철회 API
  phrasing_intents:
  - id: service_agreement
    intent: Open the data-sharing consent page
    question: How do I send the user to the third-party data sharing consent page?
  - id: service_termreject
    intent: Report that data sharing was declined
    question: How do I tell the developer server that the user declined data sharing?
  - id: statuswarning_breakoil
    intent: Check the brake oil warning light
    question: Is the brake oil warning light on for my car?
  - id: statuswarning_engineoil
    intent: Check the engine oil warning light
    question: Is the engine oil warning light on for my car?
  - id: statuswarning_lampwire
    intent: Check the lamp wire warning light
    question: Is the lamp wire warning light on for my car?
  - id: statuswarning_lowfuellight
    intent: Check the low fuel warning light
    question: Is the low fuel warning light on for my car?
  - id: statuswarning_smartkeybattery
    intent: Check the smart key battery warning light
    question: Is the smart key battery warning light on for my car?
  - id: statuswarning_tirepressurelamp
    intent: Check the tire pressure warning light
    question: Is the tire pressure warning light on for my car?
  phrasing_ops: 15
  slug: kia-default-api
artifact_total: 6
asyncapis:
- description: ''
  name: Kia Webhooks
  slug: kia-webhooks
common:
- group: other
  href: https://artifacts.apis.io/kia/capabilities/kia-capability-edges.yml
  title: Kia Business Capability Map
  type: CapabilityMap
  url: capabilities/kia-capability-edges.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.kia.com/kr/kia-connect/service/remote-control/status
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kia.com/kr/vehicles/k9/price
- group: design
  href: https://artifacts.apis.io/kia/rules/kia-rules.yml
  title: ''
  type: Spectral
  url: rules/kia-rules.yml
- group: design
  href: https://artifacts.apis.io/kia/asyncapi/kia-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kia-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/kia/security/kia-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/kia-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/kia/errors/kia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kia/conformance/kia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kia-conformance.yml
- group: auth
  href: https://artifacts.apis.io/kia/well-known/kia-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kia-security.txt
- group: agent
  href: https://artifacts.apis.io/kia/well-known/kia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kia-well-known.yml
- group: other
  href: https://artifacts.apis.io/kia/hosts/kia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kia-hosts.yml
- group: other
  href: https://artifacts.apis.io/kia/vendors/kia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kia-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.kia.com/
- group: auth
  href: https://artifacts.apis.io/kia/security/kia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kia/security/kia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kia.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.kia.com/web/v1/kia/main
- group: operate
  title: ''
  type: FAQ
  url: https://developer.kia.com/web/v1/kia/faqs
- group: operate
  title: ''
  type: Support
  url: https://developer.kia.com/web/v1/kia/tech_support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.kia.com/web/v1/kia/terms_of_use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kia.com/us/en/privacy
coverage:
  detail: Kia publishes a documented Korea-market connected-car API through KIA Developers (developer.kia.com) with partner access via its service console, but no OpenAPI or other machine-readable contract; the contract in openapi/_ae-authored/ was generated by API Evangelist from that documentation.
  evidence:
  - status: 200
    url: https://developer.kia.com/web/v1/kia/main
  - status: 200
    url: https://developer.kia.com/web/v1/kia/specification/account
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-13'
description: 'Kia Corporation is a South Korean automaker. Through KIA Developers (developer.kia.com) it publishes a Korea-market connected-car data API: OAuth2 account APIs, personal-data consent APIs, and vehicle profile, status (odometer, range, EV battery/charging) and warning-lamp data for partner services.'
image: https://www.kia.com/etc.clientlibs/settings/wcm/designs/eut/clientlib/resources/rbr/kia-company-logo.jpg
layout: provider
modified: '2026-10-13'
name: Kia
nav: Providers
network: true
overview: 'Kia is listed with 2 APIs on the [APIs.io](https://apis.io/) network: 계정 API and 개인정보 제공 동의 및 철회 API. Tagged areas include Automotive, Connected Vehicles, Vehicle Data, OAuth, and Company.


  The Kia catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kia''s developer surface includes pricing, documentation, FAQ, support, and 17 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Kia API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: kia-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.41
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 22.7
    developer_ergonomics: 17.4
    discoverability: 83.9
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 28.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kia/kia-2026-11-03T134411.png
security:
- kind: domain-security
  name: Kia Domain Security
  slug: kia-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Kia Vulnerability Disclosure
  slug: kia-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kia
tags:
- Automotive
- Connected Vehicles
- Vehicle Data
- OAuth
- Company
- Authentication
website: https://www.kia.com/
---
