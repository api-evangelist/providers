---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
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
  score: 39.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Africa's Talking Agentic Access
  operation_count: 14
  slug: africastalking-agentic-access
  summary_line: 14 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.africastalking.com/version1
  baseurl_source: declared
  description: Distribute mobile airtime to recipients.
  name: Africa's Talking Airtime API
  slug: africastalking-airtime-api
- baseURL: https://api.africastalking.com/version1
  baseurl_source: declared
  description: Disburse mobile data bundles to recipients.
  name: Africa's Talking Mobile Data API
  slug: africastalking-mobile-data-api
- baseURL: https://api.africastalking.com/version1
  baseurl_source: declared
  description: Mobile C2B checkout, B2C, and B2B mobile money transfers.
  name: Africa's Talking Payments API
  slug: africastalking-payments-api
- baseURL: https://api.africastalking.com/version1
  baseurl_source: declared
  description: Premium SMS subscriptions and checkout tokens.
  name: Africa's Talking Premium SMS API
  slug: africastalking-premium-sms-api
- baseURL: https://api.africastalking.com/version1
  baseurl_source: declared
  description: Send single and bulk SMS and fetch inbox messages.
  name: Africa's Talking SMS API
  slug: africastalking-sms-api
- baseURL: https://api.africastalking.com/version1
  baseurl_source: declared
  description: Outbound calls, transfers, queue status, and media upload.
  name: Africa's Talking Voice API
  slug: africastalking-voice-api
artifact_total: 41
collections:
- collection_type: open
  name: Africa's Talking Airtime API
  slug: open-africastalking-airtime-api
- collection_type: open
  name: Africa's Talking Airtime Mobile Data API
  slug: open-africastalking-mobile-data-api
- collection_type: open
  name: Africa's Talking Airtime Payments API
  slug: open-africastalking-payments-api
- collection_type: open
  name: Africa's Talking Airtime Premium SMS API
  slug: open-africastalking-premium-sms-api
- collection_type: open
  name: Africa's Talking Airtime SMS API
  slug: open-africastalking-sms-api
- collection_type: open
  name: Africa's Talking Airtime Voice API
  slug: open-africastalking-voice-api
- collection_type: open
  name: Africa's Talking API
  slug: open-africastalking
common:
- group: design
  href: https://artifacts.apis.io/africastalking/rules/africastalking-rules.yml
  title: ''
  type: Spectral
  url: rules/africastalking-rules.yml
- group: design
  href: https://artifacts.apis.io/africastalking/json-ld/africastalking-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/africastalking-context.jsonld
- group: design
  href: https://artifacts.apis.io/africastalking/vocabulary/africastalking-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/africastalking-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/africastalking/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/africastalking/data-model/africastalking-data-model.yml
  title: ''
  type: DataModel
  url: data-model/africastalking-data-model.yml
- group: start
  href: https://artifacts.apis.io/africastalking/sandbox/africastalking-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/africastalking-sandbox.yml
- group: design
  href: https://artifacts.apis.io/africastalking/errors/africastalking-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/africastalking-problem-types.yml
- group: design
  href: https://artifacts.apis.io/africastalking/conformance/africastalking-conformance.yml
  title: ''
  type: Conformance
  url: conformance/africastalking-conformance.yml
- group: agent
  href: https://artifacts.apis.io/africastalking/llms/africastalking-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/africastalking-llms.txt
- group: auth
  href: https://artifacts.apis.io/africastalking/well-known/africastalking-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/africastalking-help-security.txt
- group: agent
  href: https://artifacts.apis.io/africastalking/well-known/africastalking-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/africastalking-well-known.yml
- group: other
  href: https://artifacts.apis.io/africastalking/hosts/africastalking-hosts.yml
  title: ''
  type: Hosts
  url: hosts/africastalking-hosts.yml
- group: build
  href: https://artifacts.apis.io/africastalking/integrations/africastalking-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/africastalking-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/africastalking/vendors/africastalking-vendors.yml
  title: ''
  type: Vendors
  url: vendors/africastalking-vendors.yml
- group: build
  href: https://artifacts.apis.io/africastalking/packages/africastalking-packages.yml
  title: ''
  type: SDKs
  url: packages/africastalking-packages.yml
- group: build
  href: https://artifacts.apis.io/africastalking/packages/africastalking-packages.yml
  title: ''
  type: Packages
  url: packages/africastalking-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://africastalking.com/terms_of_service
- group: operate
  title: ''
  type: Support
  url: http://help.africastalking.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.africastalking.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://africastalking.com/privacy_policy
- group: start
  title: ''
  type: Login
  url: https://account.africastalking.com/auth/login/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.africastalking.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://africastalking.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: http://help.africastalking.com/en/articles/2443414-getting-started-on-africa-s-talking
- group: company
  title: ''
  type: Blog
  url: https://africastalking.com/blog
- group: other
  href: https://artifacts.apis.io/africastalking/capabilities/africastalking-capability-edges.yml
  title: Africa's Talking Business Capability Map
  type: CapabilityMap
  url: capabilities/africastalking-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/africastalking/agentic-access/africastalking-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/africastalking-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/africastalking/security/africastalking-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/africastalking-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/africastalking/authentication/africastalking-authentication.yml
  title: ''
  type: Authentication
  url: authentication/africastalking-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AfricasTalkingLtd
- group: company
  title: ''
  type: Website
  url: https://africastalking.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.africastalking.com
- group: commercial
  href: https://artifacts.apis.io/africastalking/plans/africastalking-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/africastalking-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/africastalking/rate-limits/africastalking-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/africastalking-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/africastalking/finops/africastalking-finops.yml
  title: ''
  type: FinOps
  url: finops/africastalking-finops.yml
coverage:
  checked: '2026-12-07'
  detail: Developer documentation is served as a JavaScript single-page app with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://developers.africistalking.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-20'
description: Africa's Talking is a pan-African communications platform that exposes a unified set of REST APIs for SMS, USSD, Voice, Airtime, Mobile Data, and Payments. Developers authenticate with an apiKey and username and reach mobile subscribers across Kenya, Nigeria, Uganda, Tanzania, Rwanda, and other African markets through carrier integrations.
finops:
- has_sources: true
  method: generated
  name: Africa's Talking Finops
  primary_unit: ''
  service_category: Communications
  slug: africastalking-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/africastalking.png
json_schemas:
- name: CheckoutTokenResponse
  property_count: 2
  slug: africastalking-checkout-token-response
- name: FetchMessagesResponse
  property_count: 1
  slug: africastalking-fetch-messages-response
- name: MakeCallRequest
  property_count: 4
  slug: africastalking-make-call-request
- name: MakeCallResponse
  property_count: 2
  slug: africastalking-make-call-response
- name: MobileB2BRequest
  property_count: 9
  slug: africastalking-mobile-b2-brequest
- name: MobileB2BResponse
  property_count: 4
  slug: africastalking-mobile-b2-bresponse
- name: MobileB2CRequest
  property_count: 3
  slug: africastalking-mobile-b2-crequest
- name: MobileB2CResponse
  property_count: 4
  slug: africastalking-mobile-b2-cresponse
- name: MobileCheckoutRequest
  property_count: 7
  slug: africastalking-mobile-checkout-request
- name: MobileCheckoutResponse
  property_count: 3
  slug: africastalking-mobile-checkout-response
- name: MobileDataRequest
  property_count: 3
  slug: africastalking-mobile-data-request
- name: MobileDataResponse
  property_count: 1
  slug: africastalking-mobile-data-response
- name: SendAirtimeRequest
  property_count: 3
  slug: africastalking-send-airtime-request
- name: SendAirtimeResponse
  property_count: 5
  slug: africastalking-send-airtime-response
- name: SendMessageRequest
  property_count: 9
  slug: africastalking-send-message-request
- name: SendMessageResponse
  property_count: 1
  slug: africastalking-send-message-response
- name: SubscriptionRequest
  property_count: 5
  slug: africastalking-subscription-request
- name: SubscriptionResponse
  property_count: 2
  slug: africastalking-subscription-response
jsonld:
- class_count: 19
  name: Africastalking Context
  property_count: 43
  slug: africastalking-context
layout: provider
modified: '2026-10-06'
name: Africa's Talking
nav: Providers
network: true
overview: 'Africa''s Talking publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Airtime API, Mobile Data API, Payments API, and 3 more. Tagged areas include Communications, SMS, USSD, Voice, and Airtime.


  The Africa''s Talking catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Africa''s Talking''s developer surface includes sandbox, support, pricing, getting-started guide, engineering blog, authentication, documentation, and 28 more developer resources.'
plans:
- name: Africa's Talking Plans Pricing
  plan_count: 2
  slug: africastalking-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: Africa's Talking Rate Limits
  slug: africastalking-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Africa's Talking API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 3
  slug: africastalking-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 20.4
      score: 20.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.51
  coverage:
    artifact_dirs: 32
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 68.9
    developer_ergonomics: 60.9
    discoverability: 83.9
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 20.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/africastalking/africastalking-2026-06-20T165713.png
security:
- kind: authentication
  name: Africa's Talking Authentication
  slug: africastalking-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Africa's Talking Domain Security
  slug: africastalking-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: africastalking-premium-sms-subscription-management
  slug: africastalking-premium-sms-subscription-management
  url: https://artifacts.apis.io/africastalking/skills/africastalking-premium-sms-subscription-management.md
- name: africastalking-sms-send-and-fetch
  slug: africastalking-sms-send-and-fetch
  url: https://artifacts.apis.io/africastalking/skills/africastalking-sms-send-and-fetch.md
slug: africastalking
tags:
- Communications
- SMS
- USSD
- Voice
- Airtime
- Mobile Data
- Payments
- Africa
website: https://africastalking.com
---
