---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:Partner Gated
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: Network-based verification that the mobile number a user declares is the number of the SIM the request is actually coming from, used to replace or reinforce SMS OTP. Singtel documents this as the CAMA
  name: SingVerify Number Verify API
  slug: singverify-number-verify-api
- description: Real-time signal indicating whether the SIM bound to a mobile number has been changed recently, so that a relying party can block account-takeover attempts that rely on intercepting SMS one-time passc
  name: SingVerify SIM Swap API
  slug: singverify-sim-swap-api
- description: Verifies whether a mobile device is within an expected area or country at the time of a login or transaction, using network-derived location rather than handset GPS. Maps to the CAMARA Device Location
  name: SingVerify Device Location API
  slug: singverify-device-location-api
- description: Reports whether a subscriber's device is currently roaming outside Singapore, used as a risk signal in fraud and authentication decisions. Maps to the CAMARA Device Roaming Status / Device Status fami
  name: SingVerify Device Roaming API
  slug: singverify-device-roaming-api
- description: Detects whether a user is on an active voice call at the moment they attempt a high-value transaction, a signal used to interdict authorised-push-payment and social-engineering fraud. This is Singtel'
  name: SingVerify Scam Sniffer API
  slug: singverify-scam-sniffer-api
- description: Application-to-person SMS sending and receiving for business applications, sold as part of the Singtel CPaaS portfolio. The public page describes the capability and benefits but publishes no endpoint,
  name: Singtel CPaaS SMS API
  slug: singtel-cpaas-sms-api
- description: Programmable voice / VoIP calling embedded into business applications, sold as part of the Singtel CPaaS portfolio. As with the SMS API, the public page is a product description with an enquiry form —
  name: Singtel CPaaS Voice API
  slug: singtel-cpaas-voice-api
artifact_total: 9
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.singtel.com/business/products-services/mobility/plans
- group: company
  title: ''
  type: Newsroom
  url: https://www.singtel.com/business/smb/solutions/media
- group: agent
  href: https://artifacts.apis.io/singtel/llms/singtel-support-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/singtel-support-llms.txt
- group: agent
  href: https://artifacts.apis.io/singtel/llms/singtel-consumer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/singtel-consumer-llms.txt
- group: agent
  href: https://artifacts.apis.io/singtel/llms/singtel-about-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/singtel-about-llms.txt
- group: other
  href: https://artifacts.apis.io/singtel/hosts/singtel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/singtel-hosts.yml
- group: build
  href: https://artifacts.apis.io/singtel/integrations/singtel-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/singtel-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/singtel/vendors/singtel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/singtel-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.singtel.com/personal/products-services/tv/eform/sign-up
- group: auth
  href: https://artifacts.apis.io/singtel/security/singtel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/singtel-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/singtel/security/singtel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/singtel-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://vdp.singtel.com/
- group: agent
  href: https://artifacts.apis.io/singtel/llms/singtel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/singtel-llms.txt
- group: design
  href: https://artifacts.apis.io/singtel/conformance/singtel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/singtel-conformance.yml
- group: design
  href: https://artifacts.apis.io/singtel/lifecycle/singtel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/singtel-lifecycle.yml
- group: company
  title: ''
  type: Website
  url: https://www.singtel.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/singtel
- group: company
  title: ''
  type: Blog
  url: https://www.singtel.com/about-us/media-centre/news-releases
- group: operate
  title: ''
  type: Support
  url: https://www.singtel.com/business/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.singtel.com/data-protection
- group: docs
  title: ''
  type: Documentation
  url: https://www.singtel.com/business/products-services/mobility/singverify
- group: docs
  title: ''
  type: Documentation
  url: https://www.singtel.com/business/products-services/mobility/mobility-solutions/singtel-cpaas
- group: docs
  title: ''
  type: Documentation
  url: https://www.singtel.com/business/products-services/5g/paragon
- group: docs
  title: ''
  type: Documentation
  url: https://www.singtel.com/business/products-services/5g/paragon-for-telcos
- group: docs
  title: ''
  type: Documentation
  url: https://www.singtel.com/business/products-services/iot
- group: docs
  title: ''
  type: Documentation
  url: https://www.singtel.com/business/products-services/5g/paragon-for-enterprises
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.singtel.com/business/products-services/mobility/terms/singverify-tnc
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://www.singtel.com/standard-agreement
- group: company
  title: ''
  type: Partner
  url: https://adunaglobal.com/
- group: company
  title: ''
  type: Partner
  url: https://baex.bridgealliance.com/
- group: other
  title: ''
  type: Standard
  url: https://camaraproject.org/
- group: commercial
  href: https://artifacts.apis.io/singtel/terms/singtel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/singtel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/singtel/privacy/singtel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/singtel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/singtel/eligibility/singtel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/singtel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/singtel/ai-preferences/singtel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/singtel-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/singtel/data-license/singtel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/singtel-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: API documentation pages require enterprise enquiry forms, and no OpenAPI spec is publicly available (api.singtel.com/openapi.json returned 404).
  evidence:
  - status: 404
    url: https://api.singtel.com/openapi.json
  reason: partner-login
  state: gated
created: '2026-07-25'
description: 'Singtel (Singapore Telecommunications Limited) is Singapore''s largest mobile network operator and the anchor communications group of Southeast Asia, with a regional footprint that includes Optus in Australia and associate stakes in Airtel, AIS, Globe and Telkomsel. In the network-API value chain Singtel sits on the supply side: it owns the mobile network signals — SIM, line, device, location, call state — that the CAMARA specifications turn into callable APIs, and it packages them for Singapore as SingVerify, a five-API anti-fraud and identity suite built on the GSMA Open Gateway framework. It also operates Paragon, its own 5G/edge/network orchestration platform, which powers the Bridge Alliance API Exchange (BAEx) federating network APIs across Bridge Alliance member operators, and it is one of the twelve carrier equity partners in Aduna, the Ericsson-led joint venture that aggregates operator network APIs into a single global commercial channel. Its API posture, however,
  is partner-gated and sales-led: as of July 2026 there is no first-party developer portal (developer., developers., docs. and opengateway. subdomains do not resolve), no published OpenAPI, no sandbox, no SDKs and no self-serve signup. Every SingVerify and CPaaS API page on singtel.com terminates in an enterprise enquiry form, and the BAEx portal is an explicit login wall for approved partners. Developers reach Singtel''s network capabilities through aggregators — Aduna and its platform partners (Vonage, Sinch, Infobip, Google Cloud), the Bridge Alliance exchange, or identity vendors such as IPification — rather than directly from Singtel. Two surfaces do exist and are captured here: www.singtel.com publishes a first-party llms.txt family (root plus consumer, support and corporate companion files, last updated 2026-06-30) that indexes its marketing and support estate for AI systems while naming none of its APIs, and Singtel runs a footer-linked vulnerability disclosure programme at vdp.singtel.com
  and on HackerOne. api.singtel.com is a live Apigee gateway behind Imperva that answers every unrouted path with an Apigee fault envelope — a real gateway with nothing publicly bound to it.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Singtel
nav: Providers
network: true
overview: 'Singtel is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, Singapore, Mobile Network Operator, Network APIs, and CAMARA.


  Singtel''s developer surface includes pricing, signup flow, engineering blog, support, documentation, and 31 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 20.4
      score: 35.7
      weight: 0.15
    base: 24.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.33
  coverage:
    artifact_dirs: 18
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 26.3
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/singtel/singtel-2026-09-02T155612.png
security:
- kind: domain-security
  name: Singtel Domain Security
  slug: singtel-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Singtel Vulnerability Disclosure
  slug: singtel-vulnerability-disclosure
  summary_line: Hackerone
slug: singtel
tags:
- Telecommunications
- Singapore
- Mobile Network Operator
- Network APIs
- CAMARA
- Open Gateway
- SIM Swap
- Identity Verification
- Fraud Prevention
- CPaaS
- Messaging
- Voice
- IoT
- 5G
- Edge Computing
- Aduna
website: https://www.singtel.com/
---
