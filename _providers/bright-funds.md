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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.brightfunds.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hello.brightfunds.org/
- group: start
  title: ''
  type: Login
  url: https://www.brightfunds.org/login/
- group: operate
  title: ''
  type: Support
  url: https://www.brightfunds.org/faq/
- group: company
  title: ''
  type: Blog
  url: https://www.brightfunds.org/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brightfunds.org/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brightfunds.org/privacy_policy/
- group: auth
  href: https://artifacts.apis.io/bright-funds/authentication/bright-funds-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bright-funds-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bright-funds/scopes/bright-funds-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bright-funds-scopes.yml
- group: agent
  href: https://artifacts.apis.io/bright-funds/well-known/bright-funds-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bright-funds-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bright-funds/well-known/bright-funds-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bright-funds-security.txt
- group: design
  href: https://artifacts.apis.io/bright-funds/conformance/bright-funds-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bright-funds-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bright-funds/security/bright-funds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bright-funds-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bright-funds/security/bright-funds-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bright-funds-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bright-funds/well-known/bright-funds-security.txt
  title: ''
  type: Security
  url: well-known/bright-funds-security.txt
- group: agent
  href: https://artifacts.apis.io/bright-funds/llms/bright-funds-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bright-funds-llms.txt
created: '2026-07-17'
description: Bright Funds is a workplace-giving, corporate grants, and employee volunteering platform (now part of Submittable) that lets employers run donation, matching-gift, and volunteering programs for their employees and route funds to vetted nonprofits. The platform operates a live OpenID Connect / OAuth 2.0 authorization server at www.brightfunds.org for single sign-on and API integrations (authorization_code, client_credentials, and refresh_token grants; RS256 id_tokens; openid/profile/email/write/update scopes). It publishes a PGP-signed security.txt but no standalone developer portal or OpenAPI specification. Surfaced as a portfolio company of Bloomberg Beta and enriched into the API Evangelist network from its public identity and well-known discovery surface.
image: https://cdn.prod.website-files.com/64c3f11f46b35cb5f865c514/66994cfea9422c379d8041d9_BrightFunds_Icon_Webflow-256.png
layout: provider
modified: '2026-07-18'
name: Bright Funds
nav: Providers
network: true
overview: 'Bright Funds is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Workplace Giving, Corporate Social Responsibility, Employee Engagement, and Non-Profit.


  Bright Funds'' developer surface includes support, engineering blog, authentication, and 13 more developer resources.'
random_paper: 29
scopes:
- name: Bright Funds Scopes
  scope_count: 7
  slug: bright-funds-scopes
  summary_line: 7 scopes · authorizationCode/clientCredentials
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 20.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.01
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 24.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bright-funds/bright-funds-2026-07-25T203821.png
security:
- kind: authentication
  name: Bright Funds Authentication
  slug: bright-funds-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Bright Funds Domain Security
  slug: bright-funds-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bright Funds Vulnerability Disclosure
  slug: bright-funds-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bright-funds
tags:
- Company
- Workplace Giving
- Corporate Social Responsibility
- Employee Engagement
- Non-Profit
- Grants Management
- Donations
- Volunteering
- OAuth
- Authentication
website: https://www.brightfunds.org/
---
