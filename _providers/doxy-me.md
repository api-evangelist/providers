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
api_count: 1
apis:
- description: Telehealth platform offering video calls for clinicians and patients.
  name: Doxy.me API
  slug: doxy-me-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/doxy-me/well-known/doxy-me-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/doxy-me-status-security.txt
- group: start
  title: ''
  type: SignUp
  url: https://doxy.me/site/signup-test
- group: operate
  href: https://artifacts.apis.io/doxy-me/changelog/doxy-me-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/doxy-me-changelog.yml
- group: design
  href: https://artifacts.apis.io/doxy-me/conformance/doxy-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/doxy-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/doxy-me/llms/doxy-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doxy-me-llms.txt
- group: auth
  href: https://artifacts.apis.io/doxy-me/well-known/doxy-me-helpcenter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/doxy-me-helpcenter-security.txt
- group: agent
  href: https://artifacts.apis.io/doxy-me/well-known/doxy-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doxy-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/doxy-me/hosts/doxy-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/doxy-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/doxy-me/vendors/doxy-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/doxy-me-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://doxy.me/site/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://doxy.me/site/about/contact/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.doxy.me/
- group: auth
  title: ''
  type: Security
  url: https://doxy.me/site/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://doxy.me/site/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://doxy.me/site/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://doxy.me/site/media/doxy-me-pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://doxy.me/site/product/releases
- group: company
  title: ''
  type: Blog
  url: https://doxy.me/site/media/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developer.doxy.me/
- group: auth
  href: https://artifacts.apis.io/doxy-me/security/doxy-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doxy-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://doxy.me/
- group: commercial
  href: https://artifacts.apis.io/doxy-me/terms/doxy-me-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/doxy-me-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/doxy-me/privacy/doxy-me-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/doxy-me-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/doxy-me/eligibility/doxy-me-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/doxy-me-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/doxy-me/ai-preferences/doxy-me-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/doxy-me-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/doxy-me/data-license/doxy-me-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/doxy-me-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: Doxy.me provides a telehealth platform but no OpenAPI or other machine‑readable API spec is publicly available.
  evidence:
  - status: 200
    url: https://doxy.me/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: Doxy.me provides a simple, free, and secure telehealth platform that enables healthcare providers to conduct video visits with patients without the need for downloads or installations. The service supports up to one million providers worldwide, offering HIPAA‑compliant video, screen sharing, and chat features. Users can sign up in under a minute, and the platform emphasizes privacy, ease of use, and integration with existing practice workflows.
image: https://framerusercontent.com/assets/MU291SUIPq1s82zgml4MsL3OKc.jpg
layout: provider
modified: '2026-10-27'
name: Doxy.me
nav: Providers
network: true
overview: 'Doxy.me is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telehealth, Video, HIPAA, and Free.


  Doxy.me''s developer surface includes signup flow, changelog, support, pricing, engineering blog, documentation, and 20 more developer resources.'
random_paper: 27
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.86
      facet: regulatory
      mean: 12.1
      score: 17.8
      weight: 0.15
    base: 26.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.29
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 76.8
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.3
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/doxy-me/doxy-me-2026-11-03T131009.png
security:
- kind: domain-security
  name: Doxy.me Domain Security
  slug: doxy-me-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: doxy-me
tags:
- Company
- Telehealth
- Video
- HIPAA
- Free
- Secure
website: https://doxy.me/
---
