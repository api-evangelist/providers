---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: platform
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
    event_surface_described: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 0
  name: AiPrise Agentic Access
  operation_count: 79
  slug: aiprise-agentic-access
  summary_line: 79 operations · 57 acting
api_count: 3
apis:
- baseURL: https://api.aiprise.com/api/v1/
  baseurl_source: declared
  description: AML monitoring and custom AML data analysis.
  name: AiPrise AML Monitoring API
  slug: aiprise-aml-monitoring-api
- baseURL: https://api.aiprise.com/api/v1/
  baseurl_source: declared
  description: The Business Verification Enhanced (KYB Enhanced) API from AiPrise, for business verification enhanced (kyb enhanced).
  name: AiPrise Business Verification Enhanced (KYB Enhanced) API
  slug: aiprise-business-verification-enhanced-kyb-enhanced-api
- baseURL: https://api.aiprise.com/api/v1/
  baseurl_source: declared
  description: The Data (Business) API from AiPrise, for data (business).
  name: AiPrise Data (Business) API
  slug: aiprise-data-business-api
- baseURL: https://api.aiprise.com/api/v1/
  baseurl_source: declared
  description: Share verified records with a Recipient and track what you have shared. See the Token Sharing guide in the Product Guide for how sharing works.
  name: AiPrise Donor API
  slug: aiprise-donor-api
- baseURL: https://api.aiprise.com/api/v1/
  baseurl_source: declared
  description: Manage business documents. Requires a business_profile_id.
  name: AiPrise KYB > Document Management API
  slug: aiprise-kyb-document-management-api
- baseURL: https://api.aiprise.com/api/v1/
  baseurl_source: declared
  description: Create and manage business profiles.
  name: AiPrise KYB > Profile Management API
  slug: aiprise-kyb-profile-management-api
- baseURL: https://api.aiprise.com/api/v1/
  baseurl_source: declared
  description: One-shot business verification. No profile needed.
  name: AiPrise KYB > Quick Start API
  slug: aiprise-kyb-quick-start-api
- baseURL: https://api.aiprise.com/api/v1/
  baseurl_source: declared
  description: Legacy officer and related company endpoints. New integrations should use V2.
  name: AiPrise KYB > Related Entities V1 API
  slug: aiprise-kyb-related-entities-v1-api
- baseURL: https://api.aiprise.com/api/v1/
  baseurl_source: declared
  description: Manage related persons and companies. All new integrations should use V2. To verify V2 related entities, use run_verification_for_business_profile_id (KYB > Verification) for companies and run_verific
  name: AiPrise KYB > Related Entities V2 (Recommended) API
  slug: aiprise-kyb-related-entities-v2-recommended-api
- baseURL: https://api.aiprise.com/api/v1/
  baseurl_source: declared
  description: Run verification on V1 business officers and related companies.
  name: AiPrise KYB > Verification of Related Entities (V1) API
  slug: aiprise-kyb-verification-of-related-entities-v1-api
- baseURL: https://api.aiprise.com/api/v1/
  baseurl_source: declared
  description: Run verification against a business profile.
  name: AiPrise KYB > Verification (Profile-Based) API
  slug: aiprise-kyb-verification-profile-based-api
- baseURL: https://api.aiprise.com/api/v1/
  baseurl_source: declared
  description: Manage user documents. Requires a user_profile_id.
  name: AiPrise KYC > Document Management API
  slug: aiprise-kyc-document-management-api
- baseURL: https://api.aiprise.com/api/v1/
  baseurl_source: declared
  description: Create and manage user profiles.
  name: AiPrise KYC > Profile Management API
  slug: aiprise-kyc-profile-management-api
- baseURL: https://api.aiprise.com/api/v1/
  baseurl_source: declared
  description: One-shot user verification. No profile needed. Get User Verification URL may create a profile depending on template configuration.
  name: AiPrise KYC > Quick Start API
  slug: aiprise-kyc-quick-start-api
- baseURL: https://api.aiprise.com/api/v1/
  baseurl_source: declared
  description: Run verification against a user profile.
  name: AiPrise KYC > Verification (Profile-Based) API
  slug: aiprise-kyc-verification-profile-based-api
- baseURL: https://api.aiprise.com/api/v1/
  baseurl_source: declared
  description: Find, preview and import tokens shared with you. See the Token Sharing guide in the Product Guide for how sharing works.
  name: AiPrise Recipient API
  slug: aiprise-recipient-api
- baseURL: https://api.aiprise.com/api/v1/
  baseurl_source: declared
  description: Backend endpoints supporting the onboarding SDK. Your server calls these with your API key; the SDK itself never does, and never sees the key.
  name: AiPrise SDK API
  slug: aiprise-sdk-api
- baseURL: https://api.aiprise.com/api/v1/
  baseurl_source: declared
  description: Endpoints for review tickets on cases and profiles. Requires ticket management to be enabled for your company.
  name: AiPrise Ticket Management API
  slug: aiprise-ticket-management-api
- baseURL: https://api.aiprise.com/api/v1/
  baseurl_source: declared
  description: Health checks, registry check listings, and PDF generation.
  name: AiPrise Utilities API
  slug: aiprise-utilities-api
artifact_total: 34
asyncapis:
- description: ''
  name: Aiprise Webhooks
  slug: aiprise-webhooks
common:
- group: other
  href: https://artifacts.apis.io/aiprise/capabilities/aiprise-capability-edges.yml
  title: AiPrise Business Capability Map
  type: CapabilityMap
  url: capabilities/aiprise-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/aiprise/agentic-access/aiprise-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aiprise-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/aiprise/rate-limits/aiprise-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aiprise-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/aiprise/rules/aiprise-rules.yml
  title: ''
  type: Spectral
  url: rules/aiprise-rules.yml
- group: design
  href: https://artifacts.apis.io/aiprise/json-ld/aiprise-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aiprise-context.jsonld
- group: design
  href: https://artifacts.apis.io/aiprise/vocabulary/aiprise-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aiprise-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aiprise/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aiprise/asyncapi/aiprise-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/aiprise-webhooks.yml
- group: design
  href: https://artifacts.apis.io/aiprise/data-model/aiprise-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aiprise-data-model.yml
- group: start
  href: https://artifacts.apis.io/aiprise/sandbox/aiprise-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/aiprise-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/aiprise/authentication/aiprise-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aiprise-authentication.yml
- group: design
  href: https://artifacts.apis.io/aiprise/errors/aiprise-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aiprise-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aiprise/conformance/aiprise-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aiprise-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aiprise/llms/aiprise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiprise-llms.txt
- group: agent
  href: https://artifacts.apis.io/aiprise/well-known/aiprise-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aiprise-well-known.yml
- group: other
  href: https://artifacts.apis.io/aiprise/hosts/aiprise-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aiprise-hosts.yml
- group: other
  href: https://artifacts.apis.io/aiprise/vendors/aiprise-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aiprise-vendors.yml
- group: build
  href: https://artifacts.apis.io/aiprise/packages/aiprise-packages.yml
  title: ''
  type: SDKs
  url: packages/aiprise-packages.yml
- group: build
  href: https://artifacts.apis.io/aiprise/packages/aiprise-packages.yml
  title: ''
  type: Packages
  url: packages/aiprise-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.aiprise.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aiprise.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.aiprise.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.aiprise.com/blog/register-business-illinois-guide
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aiprise.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.aiprise.com/newsroom
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.aiprise.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.aiprise.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aiprise.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aiprise.com/reference/get_verify-get-onboarding-sdk-token-session-id
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aiprise.com/
- group: auth
  href: https://artifacts.apis.io/aiprise/security/aiprise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiprise-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiprise.com/
created: '2026-12-06'
description: AiPrise is a global compliance platform offering end‑to‑end KYB, KYC, AML and sanctions screening through AI‑driven agents. It provides a single API that aggregates data from over 500 registries and 3,000 watchlists across 200+ countries, enabling businesses to verify corporate entities, individuals and websites quickly and securely. The service combines traditional compliance checks with machine‑learning models to detect risk, streamline onboarding and maintain regulatory adherence for fintech, SaaS and enterprise customers.
image: https://cdn.prod.website-files.com/6ab386c843dcffcda20271c0/6ad66c70fec67b0a1f127d57_07f67a819e50f6084513e9504f600544_OpenGraph.png
json_schemas:
- name: AiPriseBusinessVerificationResponseV2
  property_count: 27
  slug: aiprise-ai-prise-business-verification-response-v2
- name: BusinessVerificationUrlRequest
  property_count: 13
  slug: aiprise-business-verification-url-request
- name: CustomAMLRequest
  property_count: 13
  slug: aiprise-custom-amlrequest
- name: UpdateRelatedCompanyRequestSchema
  property_count: 18
  slug: aiprise-update-related-company-request-schema
- name: UserVerificationResponseV2
  property_count: 23
  slug: aiprise-user-verification-response-v2
- name: UserVerificationUrlRequest
  property_count: 11
  slug: aiprise-user-verification-url-request
jsonld:
- class_count: 120
  name: Aiprise Context
  property_count: 382
  slug: aiprise-context
layout: provider
modified: '2026-12-06'
name: AiPrise
nav: Providers
network: true
overview: 'AiPrise publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including AML Monitoring API, Business Verification Enhanced (KYB Enhanced) API, Data (Business) API, and 16 more. Tagged areas include Company, Compliance, KYB, KYC, and AML.


  The AiPrise catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  AiPrise''s developer surface includes sandbox, authentication, support, signup flow, changelog, engineering blog, API reference, and 25 more developer resources.'
random_paper: 29
rate_limits:
- limit_count: 4
  name: AiPrise Rate Limits
  slug: aiprise-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: AiPrise API Rules
  rule_count: 57
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 10
  slug: aiprise-rules
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.53
  coverage:
    artifact_dirs: 27
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 77.7
    developer_ergonomics: 62.2
    discoverability: 80.4
    operational_transparency: 50.0
  previous_composite: 56.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aiprise/aiprise-2026-12-08T092300.png
security:
- kind: authentication
  name: AiPrise Authentication
  slug: aiprise-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AiPrise Domain Security
  slug: aiprise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: aiprise-export-donor-token
  slug: aiprise-export-donor-token
  url: https://artifacts.apis.io/aiprise/skills/aiprise-export-donor-token.md
- name: aiprise-receive-token
  slug: aiprise-receive-token
  url: https://artifacts.apis.io/aiprise/skills/aiprise-receive-token.md
slug: aiprise
tags:
- Company
- Compliance
- KYB
- KYC
- AML
website: https://aiprise.com/
---
