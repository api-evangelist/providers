---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
  score: 18.1
  scored_at: '2026-12-26'
api_count: 28
apis:
- description: Frictionless mobile-number verification that confirms ownership of the MSISDN currently in use on the device, using the operator network rather than SMS one-time-passcodes. Implements the CAMARA Numbe
  name: Number Verification 2.0 (CAMARA)
  slug: number-verification-camara
- description: Earlier CAMARA Number Verification implementation, still maintained for backwards compatibility with integrations built before the 2.0 release.
  name: Number Verification 1.0 (CAMARA)
  slug: number-verification-1-camara
- description: CAMARA SIM Swap API that returns the timestamp of the most recent SIM change for a given MSISDN (latestSimChange), used by banks and fintech apps to detect SIM-swap fraud before approving high-risk op
  name: SIM Swap (CAMARA)
  slug: sim-swap-camara
- description: CAMARA-aligned identity-match API that compares user-supplied attributes (name, address, date of birth) against operator-held subscriber records and returns match/no-match indicators for KYC and onboa
  name: Match (CAMARA)
  slug: match-camara
- description: Tells callers whether a mobile number has been recycled (re-assigned to a new subscriber) since a given date, so that downstream systems can revoke stale account bindings before sending sensitive noti
  name: Number Recycling (CAMARA)
  slug: number-recycling-camara
- description: CAMARA Quality on Demand API for requesting a temporary QoS uplift on a specific UE session — used for cloud gaming, live broadcast contribution, drone control, and other latency- or throughput-sensit
  name: Quality on Demand
  slug: quality-on-demand
- description: Lists the QoS profiles a developer may request via Quality on Demand, including profile identifiers, throughput class, and latency targets.
  name: Quality of Service Profiles
  slug: qos-profiles
- description: Longer-lived QoS provisioning for enterprise customers who want a persistent QoS profile applied to a set of subscriptions. Available in DE and UK.
  name: QoS Provisioning
  slug: qos-provisioning
- description: Confirms whether an MSISDN is currently an active Vodafone subscriber. Available in UK.
  name: Active Subscriber
  slug: active-subscriber
- description: Network-based age-assurance lookup that returns whether the subscriber behind a given MSISDN is above a configured age threshold, without revealing the underlying date of birth.
  name: Age Verify
  slug: age-verify
- description: Indicates whether call forwarding is currently active on the target number — a useful signal for fraud-detection flows where divert-to- attacker is a common attack vector.
  name: Call Divert
  slug: call-divert
- description: Returns whether a subscriber is currently on their home network or roaming — useful for fraud-scoring and conditional flows that adjust behaviour based on roaming status.
  name: Home Network Check
  slug: home-network-check
- description: Resolves the underlying MVNO/host-network for a given mobile number so that callers can route their integration to the correct operator API endpoint.
  name: MVNO Discovery
  slug: mvno-discovery
- description: HLR-style lookup returning the operator, country, portability status, and basic line-type metadata for a given E.164 mobile number.
  name: Number Lookup
  slug: number-lookup
- description: Vodafone's pre-CAMARA Number Recycling lookup, retained alongside the CAMARA-aligned variant for existing integrations.
  name: Number Recycle
  slug: number-recycle
- description: Returns how long the current subscriber has held the MSISDN — short tenure is a strong signal in fraud-scoring models for newly-acquired numbers used in account takeovers.
  name: Tenure
  slug: tenure
- description: Registers a sender brand for A2P SMS and Verified Caller flows so that consumer handsets display branded sender identity rather than a raw short-code or number. Available in DE and UK.
  name: Brand Registration
  slug: brand-registration
- description: Branded-calling product that lets enterprises display a verified brand name and reason-for-call on the called party's handset. Available in UK.
  name: Verified Caller
  slug: verified-caller
- description: A2P SMS messaging gateway for sending one-time-passcodes, alerts, and marketing messages to Vodafone subscribers and onward via interconnect.
  name: SMS Messaging Hub
  slug: sms-messaging-hub
- description: Vodafone Roaming Services Network Usage Event API streams roaming network-usage events to partner operators for settlement, fraud detection, and customer-experience monitoring. Available in UK.
  name: Vodafone Roaming Services (VRS)
  slug: roaming-services
- description: Real-time, aggregated, and anonymised footfall counts per area derived from the Vodafone mobile network — used by retail, transport, and urban planning customers. Available in DE and UK.
  name: Vodafone Analytics — Real-time Footfall
  slug: analytics-realtime-footfall
- description: Orders historic, aggregated footfall datasets for a defined area and time window. Available in DE and UK.
  name: Vodafone Analytics — Footfall Historic Order
  slug: analytics-footfall-historic-order
- description: Helper API for resolving Bing-style QuadKey tile identifiers used as the spatial primary key by Vodafone Analytics Footfall products.
  name: Vodafone Analytics — Reference QuadKey Helper
  slug: analytics-reference-quadkey
- description: Free-tier aggregated location dataset for evaluating Vodafone Analytics before committing to paid Footfall products.
  name: Vodafone Analytics — Free Location Dataset
  slug: analytics-free-location-dataset
- description: Partner API for blocking a SIM (e.g. lost-or-stolen) on the Vodafone network on behalf of an authenticated subscriber. Available in NL.
  name: Block SIM
  slug: block-sim
- description: Partner API for retrieving a PUK unblocking code on behalf of an authenticated subscriber whose SIM is PIN-locked. Available in NL.
  name: Get PUK Code
  slug: get-puk-code
- description: TM Forum TMF931 Onboarding And Ordering Open API exposed as part of the GSMA Open Gateway Operate APIs, so that aggregators and channel partners can onboard and order CAMARA APIs across Vodafone's foo
  name: TMF931 — Onboarding And Ordering
  slug: tmf931-onboarding-ordering
- description: Vodafone API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-13); not the provider's own document.
  name: Vodafone API
  slug: vodafone-api
artifact_total: 38
common:
- group: design
  href: https://artifacts.apis.io/vodafone/rules/vodafone-rules.yml
  title: ''
  type: Spectral
  url: rules/vodafone-rules.yml
- group: design
  href: https://artifacts.apis.io/vodafone/json-ld/vodafone-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vodafone-context.jsonld
- group: design
  href: https://artifacts.apis.io/vodafone/vocabulary/vodafone-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vodafone-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vodafone/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vodafone/data-model/vodafone-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vodafone-data-model.yml
- group: design
  href: https://artifacts.apis.io/vodafone/conformance/vodafone-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vodafone-conformance.yml
- group: auth
  href: https://artifacts.apis.io/vodafone/authentication/vodafone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vodafone-authentication.yml
- group: other
  href: https://artifacts.apis.io/vodafone/hosts/vodafone-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vodafone-hosts.yml
- group: build
  href: https://artifacts.apis.io/vodafone/integrations/vodafone-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/vodafone-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vodafone/vendors/vodafone-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vodafone-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.vodafone.com/news/newsroom/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vodafone.com/site-services/terms-and-condition
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vodafone.com/site-services/privacy-and-cookies
- group: other
  title: ''
  type: Leadership
  url: https://www.vodafone.com/our-company/leadership
- group: docs
  title: ''
  type: Documentation
  url: https://developer.vodafone.com/
- group: auth
  href: https://artifacts.apis.io/vodafone/security/vodafone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vodafone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vodafone.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.vodafone.com
- group: other
  title: ''
  type: APICatalogue
  url: https://developer.vodafone.com/api-catalogue
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.vodafone.com/docs/getting-started
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/vodafone-developers/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/vodafone
- group: other
  title: ''
  type: CAMARA
  url: https://camaraproject.org
- group: build
  title: ''
  type: CAMARAGitHub
  url: https://github.com/camaraproject
- group: other
  title: ''
  type: OpenGateway
  url: https://www.gsma.com/solutions-and-impact/gsma-open-gateway/
- group: other
  title: ''
  type: VodafoneBusiness
  url: https://www.vodafone.com/business
- group: other
  title: ''
  type: IoT
  url: https://www.vodafone.com/business/iot
- group: company
  title: ''
  type: Investors
  url: https://investors.vodafone.com
- group: company
  title: ''
  type: Newsroom
  url: https://www.vodafone.com/news
- group: company
  title: ''
  type: Careers
  url: https://careers.vodafone.com
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/VodafoneGroup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vodafone
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Vodafone
- group: company
  title: ''
  type: Blog
  url: https://www.vodafone.com/news
coverage:
  checked: '2026-12-12'
  detail: Developer portal provides HTML documentation but no machine‑readable OpenAPI/AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://developer.vodafone.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-25'
description: Vodafone Group plc is a UK-headquartered (Newbury, England) multinational telecommunications company and one of the world's largest mobile and fixed network operators, with operations in 15 country markets and partner-market agreements covering 40+ additional countries across Europe and Africa. The group serves 279 million mobile customers, 5 million business customers, and manages 215+ million IoT connections through its Vodafone IoT platform. Beyond mobile and broadband connectivity, Vodafone operates one of the largest IoT/M2M businesses in the industry, invests in 70+ subsea cables, and runs financial services like M-PESA (Africa) and Vodapay. Through Vodafone Business it sells connectivity, cloud, security, and managed-mobility services to enterprises, and through the GSMA Open Gateway and CAMARA initiative it exposes a growing portfolio of standardised network APIs (Number Verify, SIM Swap, Quality on Demand, Device Location, Match, MVNO Discovery, and more) via the Vodafone
  Developer Marketplace (developer.vodafone.com), which publishes 27+ commercial and CAMARA APIs across Identity, Mobile, Analytics, Boost/QoS, and Partner categories. The Marketplace exposes sandbox and live endpoints under api-sandbox.vf-dmp.engineering.vodafone.com and api.vf-dmp.engineering.vodafone.com, with OAuth2 (Consumer Key / Consumer Secret) authentication and Postman collections for every product. Vodafone is a premier member of the CAMARA alliance hosted at the Linux Foundation, a founding participant in the GSMA Open Gateway, and one of the principal telco operators driving network-as-an-API adoption globally.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vodafone.png
json_schemas:
- name: GetV1TokenResponse
  property_count: 4
  slug: vodafone-get-v1-token-response
- name: PostOpenidconnectcibaV1TokenRequest
  property_count: 1
  slug: vodafone-post-openidconnectciba-v1-token-request
- name: PostOpenidconnectcibaV1TokenResponse
  property_count: 4
  slug: vodafone-post-openidconnectciba-v1-token-response
- name: PostV1BcAuthorizeResponse
  property_count: 4
  slug: vodafone-post-v1-bc-authorize-response
- name: PostV1TokenRequest
  property_count: 2
  slug: vodafone-post-v1-token-request
- name: PostV1TokenResponse
  property_count: 4
  slug: vodafone-post-v1-token-response
jsonld:
- class_count: 6
  name: Vodafone Context
  property_count: 7
  slug: vodafone-context
layout: provider
modified: '2026-05-25'
name: Vodafone
nav: Providers
network: true
overview: 'Vodafone is listed with 28 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, Mobile Network Operator, 5G, 4G, and Connectivity.


  The Vodafone catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vodafone''s developer surface includes authentication, documentation, getting-started guide, GitHub presence, YouTube channel, engineering blog, and 28 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Vodafone API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 1
  slug: vodafone-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.22
      facet: regulatory
      mean: 20.4
      score: 21.9
      weight: 0.15
    base: 33.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.76
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 25.2
    developer_ergonomics: 52.8
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - europe
    - united-kingdom-ireland
  previous_composite: 33.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vodafone/vodafone-2026-06-20T201126.png
security:
- kind: authentication
  name: Vodafone Authentication
  slug: vodafone-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Vodafone Domain Security
  slug: vodafone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vodafone
tags:
- Telecommunications
- Mobile Network Operator
- 5G
- 4G
- Connectivity
- Broadband
- IoT
- Open Gateway
- CAMARA
- Network APIs
- Identity
- SIM Swap
- Number Verification
- Quality on Demand
- Quality of Service
- Roaming
- SMS
- Messaging
- Analytics
- Footfall
- Location
- Vodafone Business
- M-PESA
- Mobile Financial Services
- Enterprise
- Europe
- Africa
- United Kingdom
website: https://www.vodafone.com
---
