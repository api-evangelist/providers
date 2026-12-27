---
access_model:
  confidence: high
  label: Enterprise · Approval required
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - authentication
  - documentation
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
api_count: 15
apis:
- description: 'Secure, real-time EOI decisioning on a benefit technology partner''s platform when required by an elected Guardian benefit. Employees required to submit EOI are presented the required health questions '
  name: Evidence of Insurability (EOI) API
  slug: evidence-of-insurability
- description: 'Secure, real-time access to read and update employee and dependent benefit data. Once a Guardian policy is established, benefit technology partners use the Member Benefits API endpoints to enroll and '
  name: Benefits API
  slug: benefits
- description: Secure, real-time access to Guardian benefit plan information including all of the insurance product rules, attributes, and rates required to configure a Guardian plan on a benefit technology partner'
  name: Policy API
  slug: policy
- description: Real-time quote and product info exposed through higher-level capabilities rather than lower-level APIs requiring intimate system knowledge, fronted by an orchestration layer so retail products can be
  name: Retail Individual Products
  slug: retail-individual-products
- description: Secure, real-time access to request and retrieve a quote for Guardian products. The technology partner requests a quote for any product by supplying specific details regarding the broker, policy holde
  name: Group Rating & Quoting API
  slug: group-rating-quoting
- description: Create and access membership information for the HMB membership.
  name: HMB API
  slug: hmb
- description: Centralized Underwriting Data API providing business and technical services for saving and retrieving underwriting data from the Centralized Underwriting Database. Services include saving UW data into
  name: Underwriting Data Service
  slug: underwriting-data-service
- description: Returns a list of providers with location information for Group Commercial Dental Insurance.
  name: Group Dental Provider API
  slug: group-dental-provider
- description: Generates illustrations for life insurance products.
  name: GPS Illustration API
  slug: gps-illustration
- description: 'Secure, real-time access to request provider benefits verification for members and dependents. The technology partner generates a request by supplying group policy number, patient relation to member, '
  name: Group Verification of Benefits API
  slug: group-verification-of-benefits
- description: Allows third parties such as agents and partners to securely send application prefill information related to a potential client's life or disability application, collected by the third party and inten
  name: Guardian eSuite Prefill API
  slug: esuite-prefill
- description: FileNet CM REST APIs allowing authorized external vendors and partners to add, search, retrieve, and update metadata of documents within the FileNet CM repository.
  name: IBM FileNet Content Manager API
  slug: filenet-content-manager
- description: API to post eOffer policy information.
  name: eOffer Policy External
  slug: eoffer-policy-external
- description: A Guardian Online (GOL) API that connects Avantos and SmartOffice to synchronize contact data and support SSN lookup for Avantos.
  name: Avantos to SmartOffice Contact Sync API
  slug: avantos-smartoffice-contact-sync
- description: Validates the regulatory licensing status of financial professionals or firms registered with the Financial Industry Regulatory Authority (FINRA), ensuring individuals or entities involved in securiti
  name: FINRA License Check API
  slug: finra-license-check
artifact_total: 17
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.guardianlife.com
- group: docs
  title: ''
  type: APIReference
  url: https://developer.guardianlife.com/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.guardianlife.com/getting-started
- group: operate
  title: ''
  type: FAQ
  url: https://developer.guardianlife.com/faq
- group: other
  title: ''
  type: Registration
  url: https://developer.guardianlife.com/partner/register/activate
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.guardianlife.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://developer.guardianlife.com/contact/feedback
- group: auth
  href: https://artifacts.apis.io/guardian-life/security/guardian-life-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/guardian-life-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/guardian-life/security/guardian-life-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guardian-life-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/guardian-life-insurance-co-of-america
- group: company
  title: ''
  type: Website
  url: https://www.guardianlife.com
- group: company
  title: ''
  type: About
  url: https://www.guardianlife.com/about-guardian
- group: operate
  title: ''
  type: Contact
  url: https://www.guardianlife.com/contact-us
- group: company
  title: ''
  type: PressCenter
  url: https://www.guardianlife.com/news/press-center
- group: commercial
  href: https://artifacts.apis.io/guardian-life/terms/guardian-life-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/guardian-life-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/guardian-life/eligibility/guardian-life-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/guardian-life-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/guardian-life/ai-preferences/guardian-life-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/guardian-life-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/guardian-life/data-license/guardian-life-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/guardian-life-data-license.yml
created: '2026-03-21'
description: 'The Guardian Life Insurance Company of America is one of the largest mutual life insurance companies in the United States, providing life insurance, disability income insurance, dental insurance, and other employee benefits. Guardian operates a partner developer portal, Guardian Connect, built on Apigee, exposing a catalog of group and retail insurance APIs covering evidence of insurability, member benefits enrollment, policy and plan configuration, group rating and quoting, dental provider directory and verification of benefits, underwriting data, and life illustration. The Member Benefits APIs implement the LIMRA Data Exchange (LDEx) Standards. Access is partner-gated: a partner agreement is established first, after which Guardian issues a registration code and partner key, and API keys are minted per partner app subject to administrator approval. Authentication is JWT with OpenID Connect login. No OpenAPI, Swagger, or other machine-readable contract is published publicly
  — the API reference sits behind partner login — so the APIs below are recorded from Guardian''s own public catalog descriptions.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/guardian-life.png
layout: provider
modified: '2026-08-06'
name: Guardian Life
nav: Providers
network: true
overview: 'Guardian Life is listed with 15 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Life Insurance, Disability Insurance, Dental Insurance, and Employee Benefits.


  Guardian Life''s developer surface includes API reference, getting-started guide, FAQ, support, and 14 more developer resources.'
press:
- date: ''
  title: AM Best Affirms Credit Ratings of Guardian Life Insurance ...
  url: https://news.ambest.com/newscontent.aspx?refnum=242902&altsrc=23
random_paper: 24
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.1
      facet: regulatory
      mean: 16.6
      score: 17.3
      weight: 0.15
    base: 20.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.3
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 69.6
    operational_transparency: 9.5
  previous_composite: 20.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/guardian-life/guardian-life-2026-06-20T182426.png
security:
- kind: domain-security
  name: Guardian Life Domain Security
  slug: guardian-life-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Guardian Life Vulnerability Disclosure
  slug: guardian-life-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: guardian-life
tags:
- Insurance
- Life Insurance
- Disability Insurance
- Dental Insurance
- Employee Benefits
- Benefits Administration
- Group Insurance
- Underwriting
- Claims Processing
- LDEx
- Fortune 500
website: https://www.guardianlife.com
---
