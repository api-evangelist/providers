---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API of the Octopus Authentication Server Management Console. SDO's own FAQ states "we provide comprehensive REST APIs that allow complete system control, including scripting, bulk updates, and in
  name: Octopus Management Console REST API
  slug: octopus-management-console-rest-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/secret-double-octopus/security/secret-double-octopus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/secret-double-octopus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://doubleoctopus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.doubleoctopus.com/support/solutions
- group: operate
  title: ''
  type: Support
  url: https://support.doubleoctopus.com/support/home
- group: company
  title: ''
  type: Blog
  url: https://doubleoctopus.com/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.doubleoctopus.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://doubleoctopus.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://doubleoctopus.com/website-privacy-policy/
- group: agent
  href: https://artifacts.apis.io/secret-double-octopus/llms/secret-double-octopus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/secret-double-octopus-llms.txt
- group: design
  href: https://artifacts.apis.io/secret-double-octopus/lifecycle/secret-double-octopus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/secret-double-octopus-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://support.doubleoctopus.com/support/solutions/articles/33000295981-octopus-authentication-end-of-life-end-of-support-plan
- group: operate
  href: https://artifacts.apis.io/secret-double-octopus/changelog/secret-double-octopus-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/secret-double-octopus-changelog.yml
- group: design
  href: https://artifacts.apis.io/secret-double-octopus/conformance/secret-double-octopus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/secret-double-octopus-conformance.yml
- group: auth
  href: https://artifacts.apis.io/secret-double-octopus/conformance/secret-double-octopus-conformance.yml
  title: ''
  type: Compliance
  url: conformance/secret-double-octopus-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/secret-double-octopus/plans/secret-double-octopus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/secret-double-octopus-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/secret-double-octopus/rate-limits/secret-double-octopus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/secret-double-octopus-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/secret-double-octopus/packages/secret-double-octopus-packages.yml
  title: ''
  type: Packages
  url: packages/secret-double-octopus-packages.yml
- group: commercial
  href: https://artifacts.apis.io/secret-double-octopus/terms/secret-double-octopus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/secret-double-octopus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/secret-double-octopus/privacy/secret-double-octopus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/secret-double-octopus-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/secret-double-octopus/deprecation/secret-double-octopus-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/secret-double-octopus-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/secret-double-octopus/eligibility/secret-double-octopus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/secret-double-octopus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/secret-double-octopus/ai-preferences/secret-double-octopus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/secret-double-octopus-ai-preferences.yml
created: '2026-08-26'
description: 'Secret Double Octopus (SDO) is an enterprise workforce authentication vendor whose Octopus Authentication Platform uses patented ZeroPassword technology to eliminate all user-managed passwords and deliver phishing-resistant, passwordless MFA across legacy, on-premises, cloud, and air-gapped systems. The platform covers SaaS and web apps, VPN, RDP, VDI/Citrix, Linux SSH, shared workstations, servers and domain-joined desktops, and integrates with existing identity infrastructure — Active Directory, Microsoft Entra ID and Okta — without redesign. Any authenticator is supported: mobile push, biometrics, FIDO2 security keys, X.509 smart cards, Windows Hello and OTP tokens. SDO ships an Octopus Management Console REST API for system control, scripting, bulk updates and IDM integration (SailPoint and similar), but that API is served from the customer''s own deployed Management Console and its reference is not published on a public developer portal.'
image: https://doubleoctopus.com/wp-content/uploads/2022/10/cropped-favicon_large-1-192x192.png
layout: provider
modified: '2026-08-26'
name: Secret Double Octopus
nav: Providers
network: true
overview: 'Secret Double Octopus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Authentication, Identity and Access Management, Passwordless, and Multi-Factor Authentication.


  Secret Double Octopus'' developer surface includes documentation, support, engineering blog, changelog, and 18 more developer resources.'
plans:
- name: Secret Double Octopus Plans Pricing
  plan_count: 0
  slug: secret-double-octopus-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Secret Double Octopus Rate Limits
  slug: secret-double-octopus-rate-limits
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 27.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.16
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 29.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/secret-double-octopus/secret-double-octopus-2026-09-02T154704.png
security:
- kind: authentication
  name: Secret Double Octopus Authentication
  slug: secret-double-octopus-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Secret Double Octopus Domain Security
  slug: secret-double-octopus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: secret-double-octopus
tags:
- Company
- Authentication
- Identity and Access Management
- Passwordless
- Multi-Factor Authentication
- Security
- FIDO2
- Zero Trust
- Enterprise
- Workforce Identity
website: https://doubleoctopus.com/
---
