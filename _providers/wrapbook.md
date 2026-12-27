---
access_model:
  confidence: medium
  label: Self-serve signup
  onboarding: self-serve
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.wrapbook.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.wrapbook.com/
- group: company
  title: ''
  type: Blog
  url: https://www.wrapbook.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.wrapbook.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.wrapbook.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.wrapbook.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wrapbook.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wrapbook.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wrapbook
- group: build
  title: ''
  type: Integrations
  url: https://www.wrapbook.com/integrations
- group: agent
  href: https://artifacts.apis.io/wrapbook/llms/wrapbook-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wrapbook-llms.txt
- group: agent
  href: https://artifacts.apis.io/wrapbook/well-known/wrapbook-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wrapbook-well-known.yml
- group: auth
  href: https://artifacts.apis.io/wrapbook/authentication/wrapbook-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wrapbook-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wrapbook/scopes/wrapbook-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wrapbook-scopes.yml
- group: design
  href: https://artifacts.apis.io/wrapbook/conformance/wrapbook-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wrapbook-conformance.yml
- group: operate
  href: https://artifacts.apis.io/wrapbook/changelog/wrapbook-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wrapbook-changelog.yml
- group: auth
  href: https://artifacts.apis.io/wrapbook/security/wrapbook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wrapbook-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/wrapbook/terms/wrapbook-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wrapbook-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wrapbook/privacy/wrapbook-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wrapbook-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wrapbook/eligibility/wrapbook-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wrapbook-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wrapbook/ai-preferences/wrapbook-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wrapbook-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wrapbook/data-license/wrapbook-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wrapbook-data-license.yml
created: '2026-07-17'
description: Wrapbook is an AI-powered production payroll and accounting platform for film, TV, and commercial production, combining crew onboarding, payroll, accounts payable, purchase orders, production accounting, and real-time cost reporting in one system. It integrates with accounting software including QuickBooks, Sage Intacct, Oracle NetSuite, and Acumatica, and imports budgets from Movie Magic, Hot Budget, and Showbiz. Wrapbook publishes no public developer API, but its production app exposes an RFC 8414 OAuth 2.0 authorization server with 21 read-only accounting, payroll, budget, and purchase-order scopes that power those integrations. Backed by a16z, Bessemer Venture Partners, and Uncork Capital.
image: https://avatars.githubusercontent.com/u/40865417
layout: provider
modified: '2026-10-06'
name: Wrapbook
nav: Providers
network: true
overview: 'Wrapbook is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Entertainment, Payroll, Production Accounting, and Accounts Payable.


  Wrapbook''s developer surface includes engineering blog, support, signup flow, authentication, changelog, and 17 more developer resources.'
random_paper: 29
scopes:
- name: Wrapbook Scopes
  scope_count: 21
  slug: wrapbook-scopes
  summary_line: 21 scopes · authorizationCode
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.55
      facet: regulatory
      mean: 18.8
      score: 29.1
      weight: 0.15
    base: 22.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.98
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 24.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wrapbook/wrapbook-2026-09-02T171122.png
security:
- kind: authentication
  name: Wrapbook Authentication
  slug: wrapbook-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Wrapbook Domain Security
  slug: wrapbook-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wrapbook
tags:
- Company
- Entertainment
- Payroll
- Production Accounting
- Accounts Payable
- Film
- Television
- Fintech
website: https://www.wrapbook.com/
---
