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
api_count: 1
apis:
- description: Client-facing REST API for PremiaLab's portfolio analytics, quantitative strategy database, and risk reporting platform. Protected by OAuth2/OpenID Connect; access is provisioned for institutional cli
  name: PremiaLab Client API
  slug: premialab-client-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/premialab/security/premialab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/premialab-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/premialab/authentication/premialab-authentication.yml
  title: ''
  type: Authentication
  url: authentication/premialab-authentication.yml
- group: auth
  href: https://artifacts.apis.io/premialab/scopes/premialab-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/premialab-scopes.yml
- group: agent
  href: https://artifacts.apis.io/premialab/well-known/premialab-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/premialab-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://premialab.com/
- group: company
  title: ''
  type: Blog
  url: https://premialab.com/news
- group: operate
  title: ''
  type: Support
  url: https://premialab.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://premialab.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://premialab.com/privacy
- group: other
  href: https://artifacts.apis.io/premialab/privacy/premialab-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/premialab-privacy-policy.yml
created: '2026-07-17'
description: PremiaLab is a portfolio performance and risk analytics platform for institutional investors — asset owners, asset managers, and consultants who collectively manage roughly $20 trillion in assets. Its platform provides a quantitative strategy database of more than 7,000 single- and multi-asset systematic (QIS) strategies from 18 leading investment banks, position-based risk analytics (stress tests, sensitivities and VaR across asset classes), the proprietary Premialab Pure Factors model for decomposing market risk premia, independent price verification with daily index-level reconciliation, and standardized QIS Index futures offered in partnership with Eurex. PremiaLab exposes a client-facing REST API at api.premialab.com that is protected by an OAuth2 / OpenID Connect authorization server; API access is provisioned for institutional clients rather than through self-service developer signup. This profile was surfaced as a Balderton Capital portfolio company and enriched from
  PremiaLab's public web and authentication surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/premialab.png
layout: provider
modified: '2026-07-20'
name: PremiaLab
nav: Providers
network: true
overview: 'PremiaLab is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Investment Management, and Risk Analytics.


  PremiaLab''s developer surface includes authentication, engineering blog, support, and 7 more developer resources.'
random_paper: 21
scopes:
- name: PremiaLab Scopes
  scope_count: 7
  slug: premialab-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 14.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.99
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 16.0
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/premialab/premialab-2026-09-02T151927.png
security:
- kind: authentication
  name: PremiaLab Authentication
  slug: premialab-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: PremiaLab Domain Security
  slug: premialab-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: premialab
tags:
- Company
- Financial Services
- Fintech
- Investment Management
- Risk Analytics
- Portfolio Analytics
- Quantitative Investment Strategies
- Factor Investing
website: https://premialab.com/
---
