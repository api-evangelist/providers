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
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Zelis'' partner-facing API platform, published through the Zelis developer portal and API marketplace. The catalog spans claims document search and viewing, member ID card search and viewing, provider '
  name: Zelis API
  slug: zelis-api
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.zelis.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.zelis.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.zelis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.zelis.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://marketplace.zelis.com/api-catalog/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.zelis.com/guides/getting-started-guests
- group: start
  title: ''
  type: SignUp
  url: https://devportalsignup.zelis.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://marketplace.zelis.com/connect-with-zelis/
- group: operate
  title: ''
  type: Support
  url: https://developer.zelis.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.zelis.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zelis.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zelis.com/terms-of-use/
- group: auth
  href: https://artifacts.apis.io/zelis/authentication/zelis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zelis-authentication.yml
- group: design
  href: https://artifacts.apis.io/zelis/conventions/zelis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zelis-conventions.yml
- group: design
  href: https://artifacts.apis.io/zelis/conformance/zelis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zelis-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zelis/llms/zelis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zelis-llms.txt
- group: auth
  href: https://artifacts.apis.io/zelis/security/zelis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zelis-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/zelis/terms/zelis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zelis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zelis/privacy/zelis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zelis-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/zelis/data-license/zelis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zelis-data-license.yml
created: '2026-07-17'
description: Zelis is a healthcare financial technology company that modernizes the business of healthcare by connecting payers, providers, and members through a connected platform for claims cost management, electronic payments, and member and provider communications. Its solutions span network analytics and optimization, claims pricing, editing and payment integrity, electronic provider payments (including the ZAPP platform), member engagement, price transparency and Transparency in Coverage compliance, and provider directory data. Zelis exposes these capabilities to partners through a public developer portal and API marketplace, where integrators can register for OAuth2 client-credential access to a catalog of claims, ID card, provider directory, enrollment, payments, and member-engagement communication APIs. The company serves 725+ payers and processes payments to hundreds of thousands of healthcare providers.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zelis.png
layout: provider
modified: '2026-10-06'
name: Zelis
nav: Providers
network: true
overview: 'Zelis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Healthcare Payments, Claims, and Payments.


  Zelis'' developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, support, engineering blog, and 13 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 16.6
      score: 17.8
      weight: 0.15
    base: 24.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.58
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 24.6
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zelis/zelis-2026-09-02T171548.png
security:
- kind: authentication
  name: Zelis Authentication
  slug: zelis-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: Zelis Domain Security
  slug: zelis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zelis
tags:
- Company
- Healthcare
- Healthcare Payments
- Claims
- Payments
- Price Transparency
- Provider Directory
- Member Engagement
- Insurance
- Fintech
website: https://www.zelis.com/
---
