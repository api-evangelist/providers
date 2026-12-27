---
access_model:
  confidence: high
  label: Sales-gated
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.cognism.com/pricing
  - https://help.cognism.com/hc/en-gb/articles/37383359556498-API-Requirements-Entitlements
  - https://developers.cognism.com/
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Cognism Agentic Access
  operation_count: 25
  slug: cognism-agentic-access
  summary_line: 25 operations · 1 acting
api_count: 6
apis:
- baseURL: https://app.cognism.com
  baseurl_source: declared
  description: Opt-out list lookups for GDPR/CCPA suppression.
  name: Cognism Compliance API
  phrasing_intents:
  - id: listOptOutContacts
    intent: List contacts who opted out of data processing
    question: Which contacts have opted out of Cognism data processing?
  - id: getOptOutByEmail
    intent: Check whether an email is on the opt-out list
    question: Is a particular email address on the Cognism opt-out list?
  - id: getOptOutById
    intent: Check whether a contact is on the opt-out list
    question: Is a particular contact on the Cognism opt-out list?
  phrasing_ops: 3
  slug: cognism-compliance-api
- baseURL: https://app.cognism.com
  baseurl_source: declared
  description: Match a record you already hold to a Cognism record.
  name: Cognism Enrich API
  phrasing_intents:
  - id: enrichContact
    intent: Find a company contact record for a person
    question: Can I match a person's email or phone to a company contact record?
  - id: enrichAccount
    intent: Find a company record for an account
    question: Can I match a company name or domain to a company record?
  phrasing_ops: 2
  slug: cognism-enrich-api
- baseURL: https://app.cognism.com
  baseurl_source: declared
  description: Read which fields your organisation is licensed for.
  name: Cognism Entitlement API
  phrasing_intents:
  - id: getContactEntitlement
    intent: See which contact fields I'm entitled to
    question: Which contact fields can my organisation read through the Redeem API?
  - id: getAccountEntitlement
    intent: See which account fields I'm entitled to
    question: Which account fields can my organisation read through the Redeem API?
  phrasing_ops: 2
  slug: cognism-entitlement-api
- baseURL: https://app.cognism.com
  baseurl_source: declared
  description: Reference lists of values the search filters accept.
  name: Cognism Filter API
  phrasing_intents:
  - id: listTechnologies
    intent: List technologies for filtering
    question: Which technology values can I use to filter people?
  - id: listManagementLevels
    intent: List management levels
    question: What management levels can I filter people by?
  - id: listCompanySizes
    intent: List company size bands
    question: What company size bands can I use to filter accounts?
  - id: listIndustries
    intent: List industries for filtering
    question: Which industries can I filter company search results by?
  - id: listJobFunctions
    intent: List job functions for filtering
    question: What job functions can I filter people by?
  - id: listRegions
    intent: List world regions for filtering
    question: Which world regions can I filter company search results by?
  - id: listCountries
    intent: List countries for filtering
    question: Which countries can I filter company search results by?
  - id: listStates
    intent: List states for filtering
    question: Which states can I filter company search results by?
  phrasing_ops: 14
  slug: cognism-filter-api
- baseURL: https://app.cognism.com
  baseurl_source: declared
  description: Exchange a redeem ID for the full record.
  name: Cognism Redeem API
  phrasing_intents:
  - id: redeemContacts
    intent: Redeem contact records by redeem ID
    question: How do I get full contact records for the redeem IDs returned by a search?
  - id: redeemAccounts
    intent: Get full records for account IDs
    question: How do I get complete company records for account IDs from search results?
  phrasing_ops: 2
  slug: cognism-redeem-api
- baseURL: https://app.cognism.com
  baseurl_source: declared
  description: Find contacts and companies matching a filter set.
  name: Cognism Search API
  phrasing_intents:
  - id: searchContacts
    intent: Search the database for contacts
    question: Can I search contacts by name, job title or location?
  - id: searchAccounts
    intent: Search the database for companies
    question: Can I search companies by domain, industry or headcount?
  phrasing_ops: 2
  slug: cognism-search-api
artifact_total: 52
common:
- group: other
  href: https://artifacts.apis.io/cognism/overlays/cognism-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cognism-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cognism/agentic-access/cognism-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cognism-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cognism/authentication/cognism-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cognism-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cognism/security/cognism-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cognism-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cognism/security/cognism-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cognism-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cognism/security/cognism-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cognism-domain-security.yml
- group: auth
  title: ''
  type: Security
  url: https://www.cognism.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.cognism.com/compliance
- group: design
  href: https://artifacts.apis.io/cognism/conformance/cognism-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cognism-conformance.yml
- group: design
  href: https://artifacts.apis.io/cognism/conventions/cognism-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cognism-conventions.yml
- group: design
  href: https://artifacts.apis.io/cognism/lifecycle/cognism-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cognism-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/cognism/packages/cognism-packages.yml
  title: ''
  type: Packages
  url: packages/cognism-packages.yml
- group: agent
  href: https://artifacts.apis.io/cognism/llms/cognism-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cognism-llms.txt
- group: agent
  href: https://artifacts.apis.io/cognism/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Cognism
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cognism
- group: company
  title: ''
  type: Website
  url: https://www.cognism.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.cognism.com/
- group: operate
  title: ''
  type: Support
  url: https://help.cognism.com/hc/en-gb
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cognism.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.cognism.com/demo
- group: start
  title: ''
  type: Login
  url: https://app.cognism.com/auth/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cognism.com/terms-of-website-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cognism.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/cognism/plans/cognism-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cognism-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cognism/rate-limits/cognism-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cognism-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cognism/finops/cognism-finops.yml
  title: ''
  type: FinOps
  url: finops/cognism-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.cognism.com/integrations
- group: company
  title: ''
  type: Blog
  url: https://www.cognism.com/blog/rss.xml
- group: commercial
  href: https://artifacts.apis.io/cognism/terms/cognism-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cognism-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cognism/privacy/cognism-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cognism-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cognism/compliance/cognism-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cognism-compliance.yml
- group: other
  href: https://artifacts.apis.io/cognism/eligibility/cognism-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cognism-eligibility.yml
created: '2026-05-08'
description: 'Cognism is a B2B sales intelligence platform selling verified emails, mobile numbers, direct dials, firmographic and technographic data, buying-intent signals and contact enrichment to sales, marketing and RevOps teams, with a compliance-first posture built around GDPR and CCPA. Its API is a three-service REST contract published as a Postman collection at developers.cognism.com — a Search API for finding contacts and companies by filter, an Enrich API for matching records you already hold, and a Redeem API for exchanging the resulting redeem ID for the full profile. Search and Enrich return preview records and cost nothing; credits are consumed only when a contact is redeemed for the first time. A Compliance API exposes the opt-out suppression list, and an Entitlement API reports which fields the account is licensed to receive. API access is sales-gated: it must be enabled on the subscription, field-level entitlements provisioned by Cognism, and a six-month bearer token generated
  in the application.'
examples:
- key_count: 1
  name: Cognism Account Advanced Entitlement Response
  slug: cognism-account-advanced-entitlement-response
- key_count: 1
  name: Cognism Contact Advanced Entitlement Response
  slug: cognism-contact-advanced-entitlement-response
- key_count: 2
  name: Cognism Enrich Account By Domain Advanced Entitlement Response
  slug: cognism-enrich-account-by-domain-advanced-entitlement-response
- key_count: 2
  name: Cognism Enrich Account By Domain Standard Entitlement Response
  slug: cognism-enrich-account-by-domain-standard-entitlement-response
- key_count: 2
  name: Cognism Enrich Account By Linkedinurl Advanced Entitlement Response
  slug: cognism-enrich-account-by-linkedinurl-advanced-entitlement-response
- key_count: 2
  name: Cognism Enrich Account By Linkedinurl Standard Entitlement Response
  slug: cognism-enrich-account-by-linkedinurl-standard-entitlement-response
- key_count: 2
  name: Cognism Enrich Account By Various Standard Entitlement Response
  slug: cognism-enrich-account-by-various-standard-entitlement-response
- key_count: 2
  name: Cognism Enrich Account By Website Advanced Entitlement Response
  slug: cognism-enrich-account-by-website-advanced-entitlement-response
- key_count: 2
  name: Cognism Enrich Account By Website Standard Entitlement Response
  slug: cognism-enrich-account-by-website-standard-entitlement-response
- key_count: 1
  name: Cognism Enrich Account Request
  slug: cognism-enrich-account-request
- key_count: 2
  name: Cognism Enrich Accountby Various Advanced Entitlement Response
  slug: cognism-enrich-accountby-various-advanced-entitlement-response
- key_count: 2
  name: Cognism Enrich Contact By Email Advanced Entitlement Response
  slug: cognism-enrich-contact-by-email-advanced-entitlement-response
- key_count: 2
  name: Cognism Enrich Contact By Email Standard Entitlement Response
  slug: cognism-enrich-contact-by-email-standard-entitlement-response
- key_count: 2
  name: Cognism Enrich Contact By Firstname Lastname And Website Advanced Entitlement Response
  slug: cognism-enrich-contact-by-firstname-lastname-and-website-advanced-entitlement-response
- key_count: 2
  name: Cognism Enrich Contact By Firstname Lastname And Website Standard Entitlement Response
  slug: cognism-enrich-contact-by-firstname-lastname-and-website-standard-entitlement-response
- key_count: 2
  name: Cognism Enrich Contact By Linkedinurl Advanced Entitlement Response
  slug: cognism-enrich-contact-by-linkedinurl-advanced-entitlement-response
- key_count: 2
  name: Cognism Enrich Contact By Linkedinurl Standard Entitlement Response
  slug: cognism-enrich-contact-by-linkedinurl-standard-entitlement-response
- key_count: 2
  name: Cognism Enrich Contact By Phonenumber And Firstname Advanced Entitlement Response
  slug: cognism-enrich-contact-by-phonenumber-and-firstname-advanced-entitlement-response
- key_count: 2
  name: Cognism Enrich Contact By Phonenumber And Firstname Standard Entitlement Response
  slug: cognism-enrich-contact-by-phonenumber-and-firstname-standard-entitlement-response
- key_count: 2
  name: Cognism Enrich Contact By Various Advanced Entitlement Response
  slug: cognism-enrich-contact-by-various-advanced-entitlement-response
- key_count: 2
  name: Cognism Enrich Contact By Various Standard Entitlement Response
  slug: cognism-enrich-contact-by-various-standard-entitlement-response
- key_count: 1
  name: Cognism Enrich Contact Request
  slug: cognism-enrich-contact-request
- key_count: 1
  name: Cognism Redeem Accounts By Ids Request
  slug: cognism-redeem-accounts-by-ids-request
- key_count: 2
  name: Cognism Redeem Advanced Entitlement Response
  slug: cognism-redeem-advanced-entitlement-response
- key_count: 2
  name: Cognism Redeem Contact Advanced Entitlement Response
  slug: cognism-redeem-contact-advanced-entitlement-response
- key_count: 2
  name: Cognism Redeem Contact Standard Entitlement Response
  slug: cognism-redeem-contact-standard-entitlement-response
- key_count: 1
  name: Cognism Redeem Contacts By Ids Request
  slug: cognism-redeem-contacts-by-ids-request
- key_count: 2
  name: Cognism Redeem Standard Entitlement Response
  slug: cognism-redeem-standard-entitlement-response
- key_count: 3
  name: Cognism Search Account Advanced Entitlement Response
  slug: cognism-search-account-advanced-entitlement-response
- key_count: 3
  name: Cognism Search Account Standard Entitlement Response
  slug: cognism-search-account-standard-entitlement-response
- key_count: 3
  name: Cognism Search Accounts Request
  slug: cognism-search-accounts-request
- key_count: 3
  name: Cognism Search Contacts Advanced Entitlement Response
  slug: cognism-search-contacts-advanced-entitlement-response
- key_count: 8
  name: Cognism Search Contacts Request
  slug: cognism-search-contacts-request
- key_count: 3
  name: Cognism Search Contacts Standard Entitlement Response
  slug: cognism-search-contacts-standard-entitlement-response
finops:
- has_sources: true
  method: derived
  name: Cognism Finops
  primary_unit: ''
  service_category: ''
  slug: cognism-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cognism.png
layout: provider
modified: '2026-08-13'
name: Cognism
nav: Providers
network: true
overview: 'Cognism is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Compliance API, Enrich API, Entitlement API, and 3 more. Tagged areas include Sales Intelligence, B2B, Data Enrichment, Contact Data, and GDPR.


  The Cognism catalog on APIs.io includes 1 Spectral governance ruleset.


  Cognism''s developer surface includes authentication, support, pricing, signup flow, engineering blog, and 28 more developer resources.'
plans:
- name: Cognism Plans Pricing
  plan_count: 4
  slug: cognism-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 3
  name: Cognism Rate Limits
  slug: cognism-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Cognism API Rules
  rule_count: 71
  severity_counts:
    error: 69
    hint: 0
    info: 1
    warn: 1
  slug: cognism-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 15.1
      score: 38.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.23
  coverage:
    artifact_dirs: 36
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 20.5
    developer_ergonomics: 62.2
    discoverability: 78.6
    operational_transparency: 42.9
  previous_composite: 52.2
  provenance:
    agentic_access: first-party
    conformance: derived
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cognism/cognism-2026-06-20T174713.png
security:
- kind: authentication
  name: Cognism Authentication
  slug: cognism-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Cognism Domain Security
  slug: cognism-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cognism Vulnerability Disclosure
  slug: cognism-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Cognism Trust Center
  slug: cognism-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: Build a prospect list with Cognism
  slug: cognism-build-a-prospect-list
  url: https://artifacts.apis.io/cognism/skills/cognism-build-a-prospect-list.md
- name: Enrich a CRM record with Cognism
  slug: cognism-enrich-a-crm-record
  url: https://artifacts.apis.io/cognism/skills/cognism-enrich-a-crm-record.md
- name: Honour Cognism opt-outs and entitlements
  slug: cognism-honor-opt-outs
  url: https://artifacts.apis.io/cognism/skills/cognism-honor-opt-outs.md
slug: cognism
tags:
- Sales Intelligence
- B2B
- Data Enrichment
- Contact Data
- GDPR
- Intent Data
- Lead Generation
- Firmographics
- Technographics
- Company Data
- Prospecting
- Data as a Service
website: https://www.cognism.com/
---
