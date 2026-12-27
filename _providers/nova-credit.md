---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    error_semantics: documented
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
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Unified REST API surface across Nova Credit's products (Credit Passport v4, Cash Atlas v2, Income Navigator v2, Eligibility Compass v1). Server-side clients authenticate with HTTP Basic to mint a shor
  name: Nova Credit Platform API
  slug: nova-credit-platform-api
artifact_total: 5
asyncapis:
- description: ''
  name: Nova Credit Webhooks
  slug: nova-credit-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.novacredit.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.novacredit.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.novacredit.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.novacredit.com/credit-passport/v4
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.novacredit.com/credit-passport-quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.novacredit.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://novacreditsupport.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.novacredit.com/corporate-blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/novacredit
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.novacredit.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.novacredit.com/privacy
- group: auth
  href: https://artifacts.apis.io/nova-credit/authentication/nova-credit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nova-credit-authentication.yml
- group: design
  href: https://artifacts.apis.io/nova-credit/conventions/nova-credit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nova-credit-conventions.yml
- group: design
  href: https://artifacts.apis.io/nova-credit/errors/nova-credit-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/nova-credit-error-codes.yml
- group: design
  href: https://artifacts.apis.io/nova-credit/lifecycle/nova-credit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nova-credit-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/nova-credit/sandbox/nova-credit-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nova-credit-sandbox.yml
- group: design
  href: https://artifacts.apis.io/nova-credit/asyncapi/nova-credit-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nova-credit-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nova-credit/conformance/nova-credit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nova-credit-conformance.yml
- group: design
  href: https://artifacts.apis.io/nova-credit/components/nova-credit-components.yml
  title: ''
  type: Components
  url: components/nova-credit-components.yml
- group: design
  href: https://artifacts.apis.io/nova-credit/data-model/nova-credit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nova-credit-data-model.yml
- group: agent
  href: https://artifacts.apis.io/nova-credit/mcp/nova-credit-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nova-credit-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nova-credit/llms/nova-credit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nova-credit-llms.txt
- group: auth
  href: https://artifacts.apis.io/nova-credit/security/nova-credit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nova-credit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nova-credit/security/nova-credit-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nova-credit-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/nova-credit/terms/nova-credit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nova-credit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nova-credit/privacy/nova-credit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nova-credit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nova-credit/eligibility/nova-credit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nova-credit-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nova-credit/data-license/nova-credit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nova-credit-data-license.yml
created: '2026-07-17'
description: Nova Credit is a fintech consumer-credit-data platform that gives lenders and financial institutions a single API to access unified consumer credit data from more than 26 sources — international credit bureaus, bank-transaction aggregators, payroll systems, and automated document data. Its products (Credit Passport, Cash Atlas, Income Navigator, and Eligibility Compass) let institutions underwrite qualified newcomers and thin-file applicants with translated international credit history, run cashflow-based underwriting from bank data, automate income verification with fraud detection, and speed income/asset verification for affordable housing. The developer platform exposes REST APIs over api.novacredit.com with a dedicated sandbox host, HTTP Basic to short-lived Bearer authentication, JWE-encrypted report payloads, hosted NovaConnect consent webviews, webhooks, SCIM and SSO.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nova-credit.png
layout: provider
modified: '2026-07-20'
name: Nova Credit
nav: Providers
network: true
overview: 'Nova Credit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Credit Data, Consumer Credit, Credit Bureau, and Income Verification.


  The Nova Credit catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Nova Credit''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, sandbox, and 21 more developer resources.'
random_paper: 36
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 16.6
      score: 22.0
      weight: 0.15
    base: 39.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.01
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 40.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nova-credit/nova-credit-2026-08-07T185554.png
security:
- kind: authentication
  name: Nova Credit Authentication
  slug: nova-credit-authentication
  summary_line: http-basic/http-bearer · 2 schemes
- kind: domain-security
  name: Nova Credit Domain Security
  slug: nova-credit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Nova Credit Trust Center
  slug: nova-credit-trust-center
  summary_line: trust center published
slug: nova-credit
tags:
- Company
- Credit Data
- Consumer Credit
- Credit Bureau
- Income Verification
- Underwriting
- Fintech
- Financial Services
- Lending
- Cash Flow Underwriting
- Identity
website: https://www.novacredit.com
---
