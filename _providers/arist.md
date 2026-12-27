---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
api_count: 2
apis:
- description: Arist runs its customer-facing authentication on an Auth0 tenant at auth.arist.app. The tenant publishes an RFC 8414 / OpenID Connect Discovery document anonymously, describing the authorization, toke
  name: Arist Identity (OIDC)
  slug: identity
- description: The Arist platform API host at api.arist.app fronts an Amazon API Gateway deployment and answers every anonymous request with a 403 MissingAuthenticationToken, so the surface is real but entirely cred
  name: Arist Platform API
  slug: platform
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/arist/plans/arist-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arist-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://arist.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/arist_stock/
- group: docs
  title: ''
  type: Documentation
  url: https://help.arist.co/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.arist.co/
- group: operate
  title: ''
  type: Support
  url: https://help.arist.co/contact
- group: start
  title: ''
  type: GettingStarted
  url: https://help.arist.co/article/1117-new-user-onboarding
- group: company
  title: ''
  type: Blog
  url: https://arist.com/resources/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aristco
- group: start
  title: ''
  type: Login
  url: https://arist.app/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arist.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arist.com/legal/privacy-policy
- group: other
  title: ''
  type: SubProcessors
  url: https://arist.com/legal/sub-processors
- group: auth
  title: ''
  type: Compliance
  url: https://trust.arist.co/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.arist.app/
- group: agent
  href: https://artifacts.apis.io/arist/llms/arist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arist-llms.txt
- group: agent
  href: https://artifacts.apis.io/arist/well-known/arist-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arist-well-known.yml
- group: auth
  href: https://artifacts.apis.io/arist/authentication/arist-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arist-authentication.yml
- group: auth
  href: https://artifacts.apis.io/arist/scopes/arist-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/arist-scopes.yml
- group: auth
  href: https://artifacts.apis.io/arist/security/arist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arist-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/arist/security/arist-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/arist-trust-center.yml
- group: design
  href: https://artifacts.apis.io/arist/conformance/arist-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arist-conformance.yml
- group: design
  href: https://artifacts.apis.io/arist/lifecycle/arist-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/arist-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/arist/changelog/arist-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/arist-changelog.yml
- group: design
  href: https://artifacts.apis.io/arist/conventions/arist-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arist-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/arist/terms/arist-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arist-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arist/privacy/arist-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arist-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arist/eligibility/arist-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arist-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/arist/data-license/arist-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arist-data-license.yml
created: '2026-08-02'
description: Arist is an AI-native enterprise enablement platform, founded in 2019 and headquartered in New York City, that delivers training, communications, nudges and surveys in the flow of work over SMS, WhatsApp, Slack, Microsoft Teams, email and its own web and mobile apps rather than through a traditional LMS portal. The product is packaged as an agent suite — a Needs Analysis agent that interviews employees and syncs HRIS/CRM/LMS data, a Creator agent that generates and translates courses into 50+ languages, a Core Platform and Routing agent that decides who receives what and where, and an Analytics agent that ties delivery back to business goals. Customer systems (Workday, Salesforce, SAP SuccessFactors, Cornerstone, ServiceNow, Oracle) are connected through Workato-hosted connectors rather than a publicly documented REST API; the platform API host at api.arist.app is credential-gated and no public OpenAPI, SDK or developer portal is published. Identity is handled by an Auth0 tenant
  at auth.arist.app supporting SAML and OIDC single sign-on plus one-time email passcodes.
image: https://framerusercontent.com/images/MVcgY55O8cBGMijaJPKzShyOgk.png
layout: provider
modified: '2026-08-02'
name: Arist
nav: Providers
network: true
overview: 'Arist is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Learning, Training, Enablement, and Microlearning.


  Arist''s developer surface includes documentation, support, getting-started guide, engineering blog, authentication, changelog, and 23 more developer resources.'
plans:
- name: Arist Plans Pricing
  plan_count: 0
  slug: arist-plans-pricing
random_paper: 27
scopes:
- name: Arist Scopes
  scope_count: 14
  slug: arist-scopes
  summary_line: 14 scopes · authorizationCode/clientCredentials/deviceCode
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 18.8
      score: 29.2
      weight: 0.15
    base: 27.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.82
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 50.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 28.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 29.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arist/arist-2026-08-07T161713.png
security:
- kind: authentication
  name: Arist Authentication
  slug: arist-authentication
  summary_line: openIdConnect/oauth2/saml · 3 schemes
- kind: domain-security
  name: Arist Domain Security
  slug: arist-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Arist Trust Center
  slug: arist-trust-center
  summary_line: ISO 27001, ISO 27701, ISO 42001, SOC 2 Type 2
slug: arist
tags:
- Company
- Learning
- Training
- Enablement
- Microlearning
- Human Resources
- Messaging
- Artificial Intelligence
- Employee Communications
- Software-as-a-Service
website: https://arist.com/
---
