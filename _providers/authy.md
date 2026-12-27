---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/authy/security/authy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/authy-domain-security.yml
- group: other
  title: Twilio
  type: ParentCompany
  url: https://apis.io/providers/twilio/
- group: company
  title: ''
  type: Website
  url: https://www.authy.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.twilio.com/en-us/user-authentication-identity/verify
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/twilio
- group: operate
  title: ''
  type: Support
  url: https://help.twilio.com
- group: build
  href: https://artifacts.apis.io/authy/packages/authy-packages.yml
  title: ''
  type: Packages
  url: packages/authy-packages.yml
- group: build
  href: https://artifacts.apis.io/authy/packages/authy-packages.yml
  title: ''
  type: SDKs
  url: packages/authy-packages.yml
- group: design
  href: https://artifacts.apis.io/authy/lifecycle/authy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/authy-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/authy/lifecycle/authy-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/authy-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/authy/security/authy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/authy-domain-security.yml
created: '2026-07-17'
description: Authy is a two-factor authentication (2FA) product originally built by Authy Inc. and acquired by Twilio in 2015. It provided a consumer authenticator app (TOTP soft tokens, encrypted cloud backup, and multi-device sync) alongside a developer-facing Authy API for one-time passwords over SMS and voice, soft tokens, and push authentication. Twilio has since folded the Authy developer API into the Twilio Verify API, deprecated and archived the first-party Authy client SDKs, and discontinued the Authy desktop applications in 2024. The consumer Authy mobile app remains available. New integrations are directed to Twilio Verify. This profile was surfaced as a portfolio-company lead and is enriched here from Authy's remaining public surface (marketing site, archived GitHub organization, and deprecated SDK registries).
image: https://avatars.githubusercontent.com/u/109142?v=4
layout: provider
modified: '2026-07-18'
name: Authy
nav: Providers
network: true
overview: 'Authy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Authentication, Two-Factor Authentication, 2FA, and Identity.


  Authy''s developer surface includes documentation, support, and 9 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 10.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.78
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 8.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/authy/authy-2026-07-25T201810.png
security:
- kind: domain-security
  name: Authy Domain Security
  slug: authy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: authy
tags:
- Company
- Authentication
- Two-Factor Authentication
- 2FA
- Identity
- Security
- One-Time Password
- TOTP
- Verification
- Push Authentication
website: https://www.authy.com
---
