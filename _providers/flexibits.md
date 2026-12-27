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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.flexibits.com/
- group: other
  href: https://artifacts.apis.io/flexibits/hosts/flexibits-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flexibits-hosts.yml
- group: other
  href: https://artifacts.apis.io/flexibits/vendors/flexibits-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flexibits-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flexibits
- group: auth
  href: https://artifacts.apis.io/flexibits/security/flexibits-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flexibits-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/flexibits/security/flexibits-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flexibits-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flexibits.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://flexibits.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://flexibits.com/blog
- group: operate
  title: ''
  type: Support
  url: https://flexibits.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flexibits.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flexibits.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flexibits.com
- group: commercial
  href: https://artifacts.apis.io/flexibits/terms/flexibits-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flexibits-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flexibits/privacy/flexibits-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flexibits-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flexibits/compliance/flexibits-compliance.yml
  title: ''
  type: Attestations
  url: compliance/flexibits-compliance.yml
- group: other
  href: https://artifacts.apis.io/flexibits/eligibility/flexibits-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flexibits-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flexibits/ai-preferences/flexibits-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flexibits-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/flexibits/data-license/flexibits-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flexibits-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: No OpenAPI, AsyncAPI, or GraphQL spec is publicly accessible; the only discovered GraphQL endpoint requires authentication.
  evidence:
  - status: 404
    url: https://api.flexibits.com/openapi.json
  reason: partner-login
  state: gated
created: '2026-10-27'
description: Fantastical, developed by Flexibits, offers powerful calendar and productivity applications across macOS, iOS, Windows, and Googlebook platforms. Their flagship apps, Fantastical and Cardhop, focus on intuitive scheduling, contact management, and seamless integration with various services, helping users stay organized and efficient. The company emphasizes flexibility, user-friendly design, and continuous feature enhancements to improve personal and professional productivity.
image: https://flexibits.com/img/flexibits/flexibits-loop-512x512.png
layout: provider
modified: '2026-10-27'
name: Fantastical (Flexibits)
nav: Providers
network: true
overview: 'Fantastical (Flexibits) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Calendar, Productivity, macOS, and iOS.


  Fantastical (Flexibits)''s developer surface includes pricing, engineering blog, support, and 16 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 18.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.6
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flexibits/flexibits-2026-11-03T132135.png
security:
- kind: domain-security
  name: Fantastical (Flexibits) Domain Security
  slug: flexibits-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Fantastical (Flexibits) Trust Center
  slug: flexibits-trust-center
  summary_line: SOC 2
slug: flexibits
tags:
- Company
- Calendar
- Productivity
- macOS
- iOS
website: https://flexibits.com/
---
