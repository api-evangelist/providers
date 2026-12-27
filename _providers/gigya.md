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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Gigya / SAP Customer Data Cloud REST API for accounts, identity, social login, consent, and profile data. Endpoints are data-center scoped under {service}.{dc}.gigya.com (e.g. accounts.us1.gigya.com) '
  name: Gigya REST API (SAP Customer Data Cloud)
  slug: gigya-rest-api-sap-customer-data-cloud
artifact_total: 4
common:
- group: other
  title: SAP
  type: ParentCompany
  url: https://apis.io/providers/sap/
- group: auth
  href: https://artifacts.apis.io/gigya/security/gigya-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gigya-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.sap.com/report-a-vulnerability
- group: docs
  title: ''
  type: Documentation
  url: https://help.sap.com/docs/SAP_CUSTOMER_DATA_CLOUD
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.gigya.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SAP
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.sap.com/about/trust-center.html
- group: agent
  href: https://artifacts.apis.io/gigya/well-known/gigya-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gigya-well-known.yml
- group: auth
  href: https://artifacts.apis.io/gigya/authentication/gigya-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gigya-authentication.yml
- group: build
  href: https://artifacts.apis.io/gigya/packages/gigya-packages.yml
  title: ''
  type: Packages
  url: packages/gigya-packages.yml
- group: build
  href: https://artifacts.apis.io/gigya/packages/gigya-packages.yml
  title: ''
  type: SDKs
  url: packages/gigya-packages.yml
- group: design
  href: https://artifacts.apis.io/gigya/conformance/gigya-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gigya-conformance.yml
- group: auth
  href: https://artifacts.apis.io/gigya/security/gigya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gigya-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/gigya/llms/gigya-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gigya-llms.txt
created: '2026-07-17'
description: Gigya is a customer identity and access management (CIAM) platform, acquired by SAP in 2017 and now delivered as SAP Customer Data Cloud. It provides Registration-as-a-Service (RaaS), social and passwordless login, progressive profiling, consent and preference management, and a unified customer profile store, exposed through a data-center-scoped REST API (accounts, socialize, ds, and related services under accounts.{dc}.gigya.com). Developers integrate via first-party SDKs for Web, iOS/Swift, Android, Flutter, React Native, and server-side Java, PHP, Python, and .NET, authenticating with a site API key plus signed application/user secrets or OAuth 2.0 client-credentials tokens. Originally a Mayfield-backed venture, Gigya's technology now underpins SAP's customer data and identity offering.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gigya.png
layout: provider
modified: '2026-07-19'
name: Gigya
nav: Providers
network: true
overview: 'Gigya is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Identity, Authentication, CIAM, and Customer Identity.


  Gigya''s developer surface includes documentation, authentication, and 12 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 16.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.31
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 18.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gigya/gigya-2026-07-25T215815.png
security:
- kind: authentication
  name: Gigya Authentication
  slug: gigya-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Gigya Domain Security
  slug: gigya-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gigya Vulnerability Disclosure
  slug: gigya-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gigya
tags:
- Company
- Identity
- Authentication
- CIAM
- Customer Identity
- OAuth
- SSO
- Consent Management
- SAP
website: https://developers.gigya.com/
---
