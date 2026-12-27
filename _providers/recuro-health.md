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
- description: Recuro Health's member and provider identity surface, an Auth0-hosted OpenID Connect / OAuth 2.0 authorization server. The OIDC discovery document, the RFC 8414 authorization-server metadata and the J
  name: Recuro Health Identity (OpenID Connect)
  slug: recuro-health-identity-openid-connect
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://recurohealth.com/
- group: company
  title: ''
  type: Blog
  url: https://recurohealth.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://recurohealth.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://recurohealth.com/contact/
- group: start
  title: ''
  type: SignUp
  url: https://member.recurohealth.com/
- group: start
  title: ''
  type: Login
  url: https://member.recurohealth.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://recurohealth.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://recurohealth.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/recurohealth
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/recuro-health
- group: auth
  title: ''
  type: Compliance
  url: https://recurohealth.com/hitrust/
- group: agent
  href: https://artifacts.apis.io/recuro-health/well-known/recuro-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/recuro-health-well-known.yml
- group: auth
  href: https://artifacts.apis.io/recuro-health/authentication/recuro-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/recuro-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/recuro-health/scopes/recuro-health-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/recuro-health-scopes.yml
- group: design
  href: https://artifacts.apis.io/recuro-health/conformance/recuro-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/recuro-health-conformance.yml
- group: design
  href: https://artifacts.apis.io/recuro-health/conventions/recuro-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/recuro-health-conventions.yml
- group: auth
  href: https://artifacts.apis.io/recuro-health/security/recuro-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recuro-health-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/recuro-health/security/recuro-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/recuro-health-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/recuro-health/llms/recuro-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recuro-health-llms.txt
- group: other
  title: Forge Global secondary-market listing
  type: Profile
  url: https://forgeglobal.com/recuro-health_stock/
- group: commercial
  href: https://artifacts.apis.io/recuro-health/terms/recuro-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/recuro-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/recuro-health/privacy/recuro-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/recuro-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/recuro-health/compliance/recuro-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/recuro-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/recuro-health/eligibility/recuro-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/recuro-health-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/recuro-health/data-license/recuro-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/recuro-health-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: Recuro Health runs a real but entirely private developer surface — docs.recurohealth.com is a GitHub Pages site that 302s to a GitHub login, developer.recurohealth.com is CNAMEd to a ReadMe hub that returns 404, and api.recurohealth.com answers every path with a zero-length 404 — so the only machine-readable contract reachable without credentials is the Auth0 OpenID Connect discovery document at auth.recurohealth.com.
  evidence:
  - status: 302
    url: https://docs.recurohealth.com/
  - status: 404
    url: https://developer.recurohealth.com/
  - status: 404
    url: https://api.recurohealth.com/openapi.json
  - status: 200
    url: https://auth.recurohealth.com/.well-known/openid-configuration
  reason: partner-login
  state: gated
created: '2026-08-05'
description: 'Recuro Health is an integrated digital health company operating a virtual-first care delivery platform — a "Digital Medical Home" — sold to employers, health plans, TPAs and diagnostics companies rather than to individual developers. Its configurable SaaS platform bundles core virtual care services (virtual primary care, virtual urgent care, virtual behavioral health) with supplemental benefits including on-demand counseling, pediatric behavioral health, health advocacy, prescription benefit, wellness programs and virtual MSK therapy, plus at-home lab and genomic diagnostics. Members reach care through the Recuro Care iOS/Android apps and the member.recurohealth.com web app, with identity handled by an Auth0-hosted OpenID Connect authorization server at auth.recurohealth.com. Recuro Health is HITRUST certified and absorbed WellVia Solutions. The company markets platform integration (SSO, APIs, eligibility and reporting) to its enterprise clients, but publishes no public developer
  program: its documentation host requires a GitHub login and its ReadMe developer hub is not publicly served.'
image: https://recurohealth.com/wp-content/uploads/2023/11/Logo-RecuroHealth.png
layout: provider
modified: '2026-08-05'
name: Recuro Health
nav: Providers
network: true
overview: 'Recuro Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Telehealth, and Virtual Care.


  Recuro Health''s developer surface includes engineering blog, support, signup flow, authentication, and 21 more developer resources.'
random_paper: 11
scopes:
- name: Recuro Health Scopes
  scope_count: 14
  slug: recuro-health-scopes
  summary_line: 14 scopes · authorizationCode/clientCredentials/deviceCode
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 12.1
      score: 27.2
      weight: 0.15
    base: 22.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.76
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 24.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa-cpra
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/recuro-health/recuro-health-2026-09-02T153103.png
security:
- kind: authentication
  name: Recuro Health Authentication
  slug: recuro-health-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: Recuro Health Domain Security
  slug: recuro-health-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Recuro Health Trust Center
  slug: recuro-health-trust-center
  summary_line: HITRUST CSF, HIPAA
slug: recuro-health
tags:
- Company
- Health
- Healthcare
- Telehealth
- Virtual Care
- Digital Health
- Behavioral Health
- Primary Care
- Employee Benefits
- Health Plans
- Identity
website: https://recurohealth.com/
---
