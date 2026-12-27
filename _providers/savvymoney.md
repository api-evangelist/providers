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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: JWT-based Single Sign-On REST API that lets a partner's online or mobile banking platform transfer an authenticated member into SavvyMoney without a second set of credentials. Publicly documented oper
  name: SavvyMoney SSO REST API
  slug: savvymoney-sso-rest-api
- description: Partner-facing REST API that returns select credit data for an SSO-identified member so the partner can render it inside its own experience. SavvyMoney's published Mobile Integration Guide names two o
  name: SavvyMoney External Credit API
  slug: savvymoney-external-credit-api
artifact_total: 9
common:
- group: company
  title: ''
  type: Website
  url: https://www.savvymoney.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.savvymoney.com/why-savvymoney/integration-partners/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hub.savvymoney.com
- group: operate
  title: ''
  type: Support
  url: https://www.savvymoney.com/book-a-demo/
- group: company
  title: ''
  type: Blog
  url: https://www.savvymoney.com/category/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.savvymoney.com/feed/
- group: start
  title: ''
  type: SignUp
  url: https://www.savvymoney.com/book-a-demo/
- group: start
  title: ''
  type: Login
  url: https://hub.savvymoney.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.savvymoney.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.savvymoney.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.savvymoney.com/
- group: design
  href: https://artifacts.apis.io/savvymoney/lifecycle/savvymoney-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/savvymoney-lifecycle.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.savvymoney.com/
- group: auth
  href: https://artifacts.apis.io/savvymoney/security/savvymoney-trust-center.yml
  title: ''
  type: Compliance
  url: security/savvymoney-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/savvymoney/security/savvymoney-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/savvymoney-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/savvymoney/security/savvymoney-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/savvymoney-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/savvymoney/security/savvymoney-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/savvymoney-domain-security.yml
- group: design
  href: https://artifacts.apis.io/savvymoney/conformance/savvymoney-conformance.yml
  title: ''
  type: Conformance
  url: conformance/savvymoney-conformance.yml
- group: agent
  href: https://artifacts.apis.io/savvymoney/llms/savvymoney-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/savvymoney-llms.txt
- group: agent
  href: https://artifacts.apis.io/savvymoney/well-known/savvymoney-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/savvymoney-well-known.yml
- group: auth
  href: https://artifacts.apis.io/savvymoney/scopes/savvymoney-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/savvymoney-scopes.yml
- group: build
  href: https://artifacts.apis.io/savvymoney/packages/savvymoney-packages.yml
  title: ''
  type: Packages
  url: packages/savvymoney-packages.yml
- group: operate
  href: https://artifacts.apis.io/savvymoney/changelog/savvymoney-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/savvymoney-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/savvymoney/plans/savvymoney-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/savvymoney-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/savvymoney/rate-limits/savvymoney-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/savvymoney-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/savvymoney/terms/savvymoney-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/savvymoney-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/savvymoney/privacy/savvymoney-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/savvymoney-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/savvymoney/eligibility/savvymoney-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/savvymoney-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/savvymoney/ai-preferences/savvymoney-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/savvymoney-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/savvymoney/data-license/savvymoney-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/savvymoney-data-license.yml
created: '2026-08-26'
description: 'SavvyMoney is a Dublin, California based financial technology company that supplies credit score, credit monitoring, financial wellness, pre-qualified offer and digital account-opening software to banks and credit unions. Its platform is delivered embedded inside a financial institution''s existing online and mobile banking rather than as a standalone destination, and SavvyMoney states it is live across 70+ pre-built integrations spanning 40+ digital banking platforms including Alkami, Fiserv, Q2, Lumin and Candescent. The technical surface partners integrate against is a partner-scoped REST API on creditscore.savvymoney.com: a JWT-based Single Sign-On API (authenticate, sign-on, optional browser fingerprint, prolong, log off, and a RelayPost form endpoint) that hands a partner''s authenticated member into SavvyMoney without a second credential, plus an External Credit API that returns User Status and User Credit Score data so the partner can render score, score change and
  monitoring alerts in its own UI. Embeddable iFrame widgets (score widget, offer widget, desktop and mobile dashboards) are published alongside the API, and a documented beta environment runs at creditscoretest.savvymoney.com. Credentials, the full API document and the partner hub are gated behind a partner agreement; no OpenAPI, AsyncAPI, SDK, MCP server or agent card is published publicly.'
image: https://www.savvymoney.com/wp-content/uploads/2022/12/cropped-SM_favicon-180x180-1-180x180.png
layout: provider
modified: '2026-08-26'
name: SavvyMoney
nav: Providers
network: true
overview: 'SavvyMoney is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Credit Score, Credit Monitoring, and Financial Wellness.


  SavvyMoney''s developer surface includes documentation, support, engineering blog, signup flow, changelog, and 25 more developer resources.'
plans:
- name: SavvyMoney Plans Pricing
  plan_count: 0
  slug: savvymoney-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: SavvyMoney Rate Limits
  slug: savvymoney-rate-limits
scopes:
- name: SavvyMoney Scopes
  scope_count: 36
  slug: savvymoney-scopes
  summary_line: 36 scopes
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 20.4
      score: 38.2
      weight: 0.15
    base: 34.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.03
  coverage:
    artifact_dirs: 27
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 37.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 38.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/savvymoney/savvymoney-2026-09-02T154453.png
security:
- kind: authentication
  name: SavvyMoney Authentication
  slug: savvymoney-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: SavvyMoney Domain Security
  slug: savvymoney-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SavvyMoney Vulnerability Disclosure
  slug: savvymoney-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: SavvyMoney Trust Center
  slug: savvymoney-trust-center
  summary_line: SOC 2 Type 2, CSA STAR Level 1, CSA STAR Level 2, CSA Trusted Cloud Provider, TRUSTe
slug: savvymoney
tags:
- Company
- Financial Services
- Credit Score
- Credit Monitoring
- Financial Wellness
- Banking
- Credit Union
- Fintech
- SSO
- Embedded Finance
- Lending
- Account Opening
website: https://www.savvymoney.com/
---
