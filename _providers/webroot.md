---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
- description: REST/JSON management API for the Webroot platform. Authenticate once via OAuth2 at /auth/token, then call /service/api resources with a bearer token to provision and update product licenses, place and
  name: Webroot Unity API
  slug: webroot-unity-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.webroot.com/blog/
- group: company
  title: ''
  type: Website
  url: http://www.webroot.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://unityapi.webrootcloudav.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://unityapi.webrootcloudav.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://unityapi.webrootcloudav.com/Docs/en/APIDoc/Documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://unityapi.webrootcloudav.com/docs
- group: operate
  title: ''
  type: StatusPage
  url: https://status.webroot.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.webroot.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.webroot.com/us/en/legal/privacy
- group: auth
  href: https://artifacts.apis.io/webroot/authentication/webroot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/webroot-authentication.yml
- group: design
  href: https://artifacts.apis.io/webroot/conventions/webroot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/webroot-conventions.yml
- group: design
  href: https://artifacts.apis.io/webroot/lifecycle/webroot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/webroot-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/webroot/conformance/webroot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/webroot-conformance.yml
- group: auth
  href: https://artifacts.apis.io/webroot/security/webroot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webroot-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/webroot/well-known/webroot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/webroot-well-known.yml
- group: agent
  href: https://artifacts.apis.io/webroot/llms/webroot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webroot-llms.txt
- group: commercial
  href: https://artifacts.apis.io/webroot/terms/webroot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/webroot-terms-of-service.yml
- group: docs
  href: https://artifacts.apis.io/webroot/ai-preferences/webroot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/webroot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/webroot/data-license/webroot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/webroot-data-license.yml
created: '2026-07-17'
description: Webroot is a cybersecurity company, now part of OpenText Cybersecurity, that provides cloud-based endpoint protection, DNS protection, security awareness training, and the BrightCloud threat intelligence services. Its developer surface is the Webroot Unity API — a REST/JSON platform secured with OAuth2 that lets partners and administrators manage product licenses and orders, query order information, and request endpoint status across the Webroot Global Site Manager (GSM) console. Webroot business and BrightCloud product pages now redirect into OpenText Cybersecurity, and the Unity API documentation remains actively maintained.
image: https://unityapi.webrootcloudav.com/Docs/Images/ot_favicon.png
layout: provider
modified: '2026-10-06'
name: Webroot
nav: Providers
network: true
overview: 'Webroot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Endpoint Security, Threat Intelligence, and Security.


  Webroot''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, and 14 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 25.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.76
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 25.8
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/webroot/webroot-2026-09-02T170533.png
security:
- kind: authentication
  name: Webroot Authentication
  slug: webroot-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Webroot Domain Security
  slug: webroot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: webroot
tags:
- Company
- Cybersecurity
- Endpoint Security
- Threat Intelligence
- Security
- Antivirus
- DNS Protection
- Open Text
website: http://www.webroot.com
---
