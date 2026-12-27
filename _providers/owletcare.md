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
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://owletcare.com/blogs/all.atom
- group: company
  title: ''
  type: Website
  url: https://owletcare.com/
- group: company
  title: ''
  type: Blog
  url: https://owletcare.com/blogs/all
- group: operate
  title: ''
  type: Support
  url: https://support.owletcare.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://owletcare.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://owletcare.com/policies/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://owletcare.com/customer_authentication/redirect
- group: agent
  href: https://artifacts.apis.io/owletcare/well-known/owletcare-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/owletcare-well-known.yml
- group: auth
  href: https://artifacts.apis.io/owletcare/authentication/owletcare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/owletcare-authentication.yml
- group: auth
  href: https://artifacts.apis.io/owletcare/scopes/owletcare-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/owletcare-scopes.yml
- group: auth
  href: https://artifacts.apis.io/owletcare/security/owletcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/owletcare-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/owletcare/terms/owletcare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/owletcare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/owletcare/privacy/owletcare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/owletcare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/owletcare/eligibility/owletcare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/owletcare-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/owletcare/ai-preferences/owletcare-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/owletcare-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/owletcare/data-license/owletcare-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/owletcare-data-license.yml
created: '2026-07-17'
description: Owlet (Owletcare) is a baby-monitoring technology company that builds connected-nursery hardware and companion apps for parents. Its flagship Dream Sock is marketed as an FDA-cleared smart baby monitor that tracks a sleeping infant's pulse rate, oxygen levels, movement and sleep patterns, alongside the Dream Sight HD video monitor and the combined Dream Duo system. Products pair a wearable/camera with the Owlet Dream mobile app for real-time wellness insights and notifications. The consumer storefront at owletcare.com runs on Shopify; sign-in is handled by Shopify's Customer Account API (OIDC/OAuth), and Owlet does not currently publish a first-party developer API program. This profile was surfaced as a Techstars portfolio company and enriched from Owlet's public web surface.
image: https://owletcare.com/cdn/shop/files/Owlet_Logo.png
layout: provider
modified: '2026-10-06'
name: Owletcare
nav: Providers
network: true
overview: 'Owletcare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Baby Care, Health Monitoring, Consumer Electronics, and Connected Devices.


  Owletcare''s developer surface includes engineering blog, support, signup flow, authentication, and 12 more developer resources.'
random_paper: 6
scopes:
- name: Owletcare Scopes
  scope_count: 4
  slug: owletcare-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 12.1
      score: 22.4
      weight: 0.15
    base: 17.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.33
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 19.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/owletcare/owletcare-2026-08-07T191159.png
security:
- kind: authentication
  name: Owletcare Authentication
  slug: owletcare-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Owletcare Domain Security
  slug: owletcare-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: owletcare
tags:
- Company
- Baby Care
- Health Monitoring
- Consumer Electronics
- Connected Devices
- IoT
- Sleep
- Wearables
website: https://owletcare.com/
---
