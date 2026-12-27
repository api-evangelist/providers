---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
api_count: 11
apis:
- description: The legacy Experian QAS Pro OnDemand SOAP service, still published and documented by Experian Data Quality. Eleven RPCs (DoSearch, DoRefine, DoGetAddress, DoCanSearch, DoGetLayouts, DoGetPromptSet, Do
  name: Experian Address Validate (Pro OnDemand SOAP)
  slug: address-validate-soap
- description: The region-partitioned Experian API gateway behind developer.experian.com, fronting credit, business information, KYC/KYB, decisioning and verification products. Each region runs its own OAuth2/OIDC i
  name: Experian Global Developer Platform
  slug: global-developer-platform
- baseURL: https://api.experianaperture.io
  baseurl_source: declared
  description: The Address Validation API from Experian — 13 operation(s) for address validation.
  name: Experian Address Validation API
  phrasing_intents:
  - id: getAddressDatasetsV1
    intent: List address datasets for a country
    question: Which address datasets are available for a given country?
  - id: getAddressFormatV1ByGlobalAddressKey
    intent: Format an address by its key
    question: How do I format an address when I already have its global address key?
  - id: postAddressFormatV1ByGlobalAddressKey
    intent: Format an address with a custom layout
    question: Can I format an address using my own layout?
  - id: postAddressLayoutsV1
    intent: Get address layouts for a country
    question: What address layouts exist for a country?
  - id: postAddressLayoutsV2
    intent: Create an address validation layout
    question: How do I define a new validation layout for address parsing?
  - id: getAddressLayoutsV2
    intent: List address layouts
    question: What address layouts are available?
  - id: deleteAddressLayoutsV2ByName
    intent: Delete an address layout
    question: How do I remove an address layout?
  - id: getAddressLayoutsV2ByName
    intent: Get an address layout
    question: What does a specific address layout contain?
  phrasing_ops: 17
  slug: experian-address-validation-api
- baseURL: https://api.experianaperture.io
  baseurl_source: declared
  description: The Bulk Address API from Experian — 5 operation(s) for bulk address.
  name: Experian Bulk Address API
  phrasing_intents:
  - id: getAddressBulkV1Batches
    intent: List address validation batches
    question: Which address validation batches have I submitted?
  - id: postAddressBulkV1Batches
    intent: Submit a batch of addresses for validation
    question: How do I validate a list of addresses in bulk?
  - id: postAddressBulkV1BatchesByBatchIdStart
    intent: Start processing a batch
    question: How do I kick off processing for a batch I already submitted?
  - id: getAddressBulkV1BatchesByBatchId
    intent: Check a batch's status
    question: Has my address validation batch finished yet?
  - id: getAddressBulkV1BatchesByBatchIdResults
    intent: Download a batch's validation results
    question: Where do I download the validated addresses from a batch?
  - id: postAddressBulkV1BatchesByBatchIdStop
    intent: Stop processing a batch
    question: How do I cancel a batch that's still processing?
  phrasing_ops: 6
  slug: experian-bulk-address-api
- baseURL: https://api.experianaperture.io
  baseurl_source: declared
  description: The Bulk Email API from Experian — 5 operation(s) for bulk email.
  name: Experian Bulk Email API
  phrasing_intents:
  - id: getEmailBulkV1Batches
    intent: List email validation batches
    question: Which email validation batches have I submitted?
  - id: postEmailBulkV1Batches
    intent: Submit a batch of emails for validation
    question: How do I validate a large list of email addresses in bulk?
  - id: postEmailBulkV1BatchesByBatchIdStart
    intent: Start processing an email validation batch
    question: How do I kick off processing for an email validation batch?
  - id: getEmailBulkV1BatchesByBatchId
    intent: Check an email validation batch's status
    question: Has my email validation batch finished processing?
  - id: getEmailBulkV1BatchesByBatchIdResults
    intent: Get the results of an email validation batch
    question: Which emails in my batch passed validation?
  - id: postEmailBulkV1BatchesByBatchIdStop
    intent: Stop processing an email validation batch
    question: How do I halt a bulk email validation batch that's still running?
  phrasing_ops: 6
  slug: experian-bulk-email-api
- baseURL: https://api.experianaperture.io
  baseurl_source: declared
  description: The Bulk Phone API from Experian — 5 operation(s) for bulk phone.
  name: Experian Bulk Phone API
  phrasing_intents:
  - id: getPhoneBulkV1Batches
    intent: List phone validation batches
    question: Which phone validation batches have I submitted?
  - id: postPhoneBulkV1Batches
    intent: Submit a batch of phone numbers for validation
    question: How do I validate a batch of phone numbers in bulk?
  - id: postPhoneBulkV1BatchesByBatchIdStart
    intent: Start processing a phone validation batch
    question: How do I kick off processing for a phone validation batch?
  - id: getPhoneBulkV1BatchesByBatchId
    intent: Check the status of a phone validation batch
    question: Has my phone validation batch finished yet?
  - id: getPhoneBulkV1BatchesByBatchIdResults
    intent: Get the results of a phone validation batch
    question: Where do I download the validated phone numbers from a batch?
  - id: postPhoneBulkV1BatchesByBatchIdStop
    intent: Stop processing a phone validation batch
    question: How do I cancel a phone validation batch that is still running?
  phrasing_ops: 6
  slug: experian-bulk-phone-api
- baseURL: https://api.experianaperture.io
  baseurl_source: declared
  description: The Email Validation API from Experian — 2 operation(s) for email validation.
  name: Experian Email Validation API
  phrasing_intents:
  - id: postEmailValidationV1
    intent: Validate an email address (v1)
    question: How do I check whether an email address is valid with the v1 endpoint?
  - id: postEmailValidateV2
    intent: Validate an email address (v2)
    question: How do I validate an email address with the v2 endpoint?
  phrasing_ops: 2
  slug: experian-email-validation-api
- baseURL: https://api.experianaperture.io
  baseurl_source: declared
  description: The Enrichment API from Experian — 1 operation(s) for enrichment.
  name: Experian Enrichment API
  phrasing_intents:
  - id: postEnrichmentV2
    intent: Enrich a person or business record
    question: How do I get a person's address and phone number from a name and email?
  phrasing_ops: 1
  slug: experian-enrichment-api
- baseURL: https://api.experianaperture.io
  baseurl_source: declared
  description: The Identity Append (USA only) API from Experian — 1 operation(s) for identity append (usa only).
  name: Experian Identity Append (USA only) API
  phrasing_intents:
  - id: postIdentityAppendV1
    intent: Append identity data for a person
    question: Can I append a person's address and email to their identity record?
  phrasing_ops: 1
  slug: experian-identity-append-usa-only-api
- baseURL: https://api.experianaperture.io
  baseurl_source: declared
  description: The Phone Validation API from Experian — 1 operation(s) for phone validation.
  name: Experian Phone Validation API
  phrasing_intents:
  - id: postPhoneValidateV2
    intent: Validate a phone number
    question: Is a phone number valid and active?
  phrasing_ops: 1
  slug: experian-phone-validation-api
- baseURL: https://api.experianaperture.io
  baseurl_source: declared
  description: The Reverse Phone Append (USA only) API from Experian — 1 operation(s) for reverse phone append (usa only).
  name: Experian Reverse Phone Append (USA only) API
  phrasing_intents:
  - id: postPhoneAppendV1
    intent: Look up a US phone number
    question: Can I get a name and address for a US phone number?
  phrasing_ops: 1
  slug: experian-reverse-phone-append-usa-only-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/experian/capabilities/experian-capability-edges.yml
  title: Experian Business Capability Map
  type: CapabilityMap
  url: capabilities/experian-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/experian/security/experian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/experian-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/experian/authentication/experian-authentication.yml
  title: ''
  type: Authentication
  url: authentication/experian-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.experian.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.experianaperture.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.experianaperture.io/address-validation/experian-address-validation/realtime-api-reference/api-specification/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.experian.com/get-started
- group: operate
  title: ''
  type: Support
  url: https://community.experianaperture.io/
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.experianaperture.io/global-support-policy/
- group: company
  title: ''
  type: Blog
  url: https://developer.experian.com/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/experianplc
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.experianaperture.io/more/product-roadmap/
- group: start
  title: ''
  type: SignUp
  url: https://developer.experian.com/sso/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.experian.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.experian.com/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.experian.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.edq.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.experianaperture.io/end-of-service-life-status
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/experian
- group: build
  href: https://artifacts.apis.io/experian/packages/experian-packages.yml
  title: ''
  type: Packages
  url: packages/experian-packages.yml
- group: build
  href: https://artifacts.apis.io/experian/packages/experian-packages.yml
  title: ''
  type: SDKs
  url: packages/experian-packages.yml
- group: agent
  href: https://artifacts.apis.io/experian/well-known/experian-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/experian-well-known.yml
- group: agent
  href: https://artifacts.apis.io/experian/llms/experian-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/experian-llms.txt
- group: other
  href: https://artifacts.apis.io/experian/overlays/experian-aperture-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/experian-aperture-overlay.yaml
- group: design
  href: https://artifacts.apis.io/experian/conformance/experian-conformance.yml
  title: ''
  type: Conformance
  url: conformance/experian-conformance.yml
- group: auth
  href: https://artifacts.apis.io/experian/security/experian-trust-center.yml
  title: ''
  type: Compliance
  url: security/experian-trust-center.yml
- group: design
  href: https://artifacts.apis.io/experian/errors/experian-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/experian-problem-types.yml
- group: design
  href: https://artifacts.apis.io/experian/lifecycle/experian-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/experian-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/experian/scopes/experian-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/experian-scopes.yml
- group: auth
  href: https://artifacts.apis.io/experian/security/experian-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/experian-vulnerability-disclosure.yml
- group: start
  href: https://artifacts.apis.io/experian/sandbox/experian-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/experian-sandbox.yml
- group: design
  href: https://artifacts.apis.io/experian/conventions/experian-conventions.yml
  title: ''
  type: Conventions
  url: conventions/experian-conventions.yml
- group: operate
  href: https://artifacts.apis.io/experian/changelog/experian-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/experian-changelog.yml
- group: design
  href: https://artifacts.apis.io/experian/components/experian-components.yml
  title: ''
  type: Components
  url: components/experian-components.yml
- group: design
  href: https://artifacts.apis.io/experian/data-model/experian-data-model.yml
  title: ''
  type: DataModel
  url: data-model/experian-data-model.yml
- group: agent
  href: https://artifacts.apis.io/experian/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/experian/plans/experian-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/experian-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/experian/rate-limits/experian-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/experian-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/experian/mcp/experian-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/experian-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/experian/terms/experian-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/experian-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/experian/privacy/experian-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/experian-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/experian/deprecation/experian-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/experian-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/experian/eligibility/experian-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/experian-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/experian/data-license/experian-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/experian-data-license.yml
created: '2026-09-13'
description: 'Experian plc is a global information services company and one of the three major consumer credit bureaus, operating across credit risk, identity verification, fraud prevention, marketing data and data quality. Its public API surface spans two distinct platforms: the Experian Global Developer Portal (developer.experian.com), a region-partitioned OAuth2/OpenID Connect gateway fronting credit, business information, KYC/KYB and decisioning products across the US, UK, EMEA, Brazil, India, Singapore and Australia; and Experian Data Quality / Aperture (api.experianaperture.io), which publishes machine-readable OpenAPI 3.0.4 contracts for address, email and phone validation, demographic enrichment, identity append and bulk batch processing. A legacy SOAP contract (Experian QAS Pro OnDemand) remains published and callable alongside the REST surface.'
finops:
- has_sources: true
  method: derived
  name: Experian Finops
  primary_unit: ''
  service_category: ''
  slug: experian-finops
  template: true
image: https://developer.experian.com/themes/custom/experian_devportal/logo.svg
layout: provider
modified: '2026-09-13'
name: Experian
nav: Providers
network: true
overview: 'Experian publishes 11 API contracts indexed on the [APIs.io](https://apis.io/) network, including Address Validation API, Bulk Address API, Bulk Email API, and 8 more. Tagged areas include Company, Credit Bureau, Credit Reporting, Identity Verification, and Fraud Prevention.


  The Experian catalog on APIs.io includes 1 Spectral governance ruleset.


  Experian''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 37 more developer resources.'
plans:
- name: Experian Plans Pricing
  plan_count: 0
  slug: experian-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: Experian Rate Limits
  slug: experian-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Experian API Rules
  rule_count: 54
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 4
  slug: experian-rules
score:
  band: strong
  composite: 61.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.92
  coverage:
    artifact_dirs: 40
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 59.2
    developer_ergonomics: 71.5
    discoverability: 71.4
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ireland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 61.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/experian/experian-2026-10-11T104343.png
security:
- kind: authentication
  name: Experian Authentication
  slug: experian-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Experian Domain Security
  slug: experian-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Experian Vulnerability Disclosure
  slug: experian-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Experian Trust Center
  slug: experian-trust-center
  summary_line: ISO/IEC 27001
skill_count: 4
skills:
- name: experian-address-capture
  slug: experian-address-capture
  url: https://artifacts.apis.io/experian/skills/experian-address-capture.md
- name: experian-address-layouts
  slug: experian-address-layouts
  url: https://artifacts.apis.io/experian/skills/experian-address-layouts.md
- name: experian-bulk-validation
  slug: experian-bulk-validation
  url: https://artifacts.apis.io/experian/skills/experian-bulk-validation.md
- name: experian-contact-data-enrichment
  slug: experian-contact-data-enrichment
  url: https://artifacts.apis.io/experian/skills/experian-contact-data-enrichment.md
slug: experian
tags:
- Company
- Credit Bureau
- Credit Reporting
- Identity Verification
- Fraud Prevention
- Data Quality
- Address Validation
- Email Verification
- Phone Validation
- Data Enrichment
- Financial Services
- Risk Management
website: https://www.experian.com/
---
