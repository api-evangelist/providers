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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.blueleaf.com/feed/
- group: company
  title: ''
  type: Website
  url: https://blueleaf.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.blueleaf.com/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://www.blueleaf.com/developer/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.blueleaf.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://secure.blueleaf.com/sign_in
- group: operate
  title: ''
  type: Support
  url: https://support.blueleaf.com/
- group: company
  title: ''
  type: Blog
  url: https://www.blueleaf.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blueleaf.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blueleaf.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/blueleaf/authentication/blueleaf-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blueleaf-authentication.yml
- group: auth
  href: https://artifacts.apis.io/blueleaf/scopes/blueleaf-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/blueleaf-scopes.yml
- group: agent
  href: https://artifacts.apis.io/blueleaf/well-known/blueleaf-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blueleaf-well-known.yml
- group: agent
  href: https://artifacts.apis.io/blueleaf/llms/blueleaf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blueleaf-llms.txt
- group: design
  href: https://artifacts.apis.io/blueleaf/conformance/blueleaf-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blueleaf-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.blueleaf.com/security/
- group: auth
  title: ''
  type: Security
  url: https://www.blueleaf.com/security/
- group: auth
  href: https://artifacts.apis.io/blueleaf/security/blueleaf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blueleaf-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/blueleaf/security/blueleaf-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/blueleaf-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/blueleaf/terms/blueleaf-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blueleaf-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blueleaf/privacy/blueleaf-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blueleaf-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blueleaf/compliance/blueleaf-compliance.yml
  title: ''
  type: Attestations
  url: compliance/blueleaf-compliance.yml
- group: other
  href: https://artifacts.apis.io/blueleaf/eligibility/blueleaf-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blueleaf-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blueleaf/ai-preferences/blueleaf-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blueleaf-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blueleaf/data-license/blueleaf-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blueleaf-data-license.yml
created: '2026-07-17'
description: Blueleaf is a wealth management software platform for financial advisors and enterprise RIAs that combines a branded client portal, automated investment performance reporting, account aggregation across custodians and institutions, automated billing, and portfolio rebalancing into one system. Its data-access API lets partners pull householded account balances, holdings, and transactions without handling end-user banking credentials, and it operates an OAuth 2.0 / OpenID Connect identity provider at secure.blueleaf.com. Blueleaf is backed by 500 Global and Anthemis and was added to the API Evangelist network and enriched from its public developer, security, and OIDC discovery surfaces.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blueleaf.png
layout: provider
modified: '2026-10-06'
name: BlueLeaf
nav: Providers
network: true
overview: 'BlueLeaf is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wealth Management, Fintech, Financial Advisors, and Investment Reporting.


  BlueLeaf''s developer surface includes documentation, pricing, support, engineering blog, authentication, and 20 more developer resources.'
random_paper: 32
scopes:
- name: BlueLeaf Scopes
  scope_count: 3
  slug: blueleaf-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.79
      facet: regulatory
      mean: 15.1
      score: 40.4
      weight: 0.15
    base: 30.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.81
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 33.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blueleaf/blueleaf-2026-07-25T203457.png
security:
- kind: authentication
  name: BlueLeaf Authentication
  slug: blueleaf-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: BlueLeaf Domain Security
  slug: blueleaf-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: BlueLeaf Trust Center
  slug: blueleaf-trust-center
  summary_line: SOC 2, ISO 27001
slug: blueleaf
tags:
- Company
- Wealth Management
- Fintech
- Financial Advisors
- Investment Reporting
- Account Aggregation
- Client Portal
- OAuth
- Authentication
website: https://blueleaf.com
---
