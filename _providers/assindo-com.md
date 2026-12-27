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
- group: other
  href: https://artifacts.apis.io/assindo-com/hosts/assindo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/assindo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/assindo-com/vendors/assindo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/assindo-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/assindo-com/security/assindo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assindo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://assindo.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://assindo.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://assindo.com/terms
- group: operate
  title: ''
  type: Support
  url: https://assindo.com/contact
- group: company
  title: ''
  type: Blog
  url: https://assindo.com/news/
- group: commercial
  href: https://artifacts.apis.io/assindo-com/terms/assindo-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/assindo-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/assindo-com/privacy/assindo-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/assindo-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/assindo-com/eligibility/assindo-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/assindo-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/assindo-com/ai-preferences/assindo-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/assindo-com-ai-preferences.yml
coverage:
  checked: '2026-11-02'
  detail: No public API documentation or machine-readable contract was found on the company's website or known hosts.
  evidence:
  - status: 200
    url: https://web.assindo.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-01'
description: 'Assindo is an AI phone assistant. It answers the calls you miss, screens spam and takes messages, and makes calls for you: booking appointments, getting through phone menus and waiting on hold. iPhone, Android and web. Plans from $9.99/month.'
image: https://assindo.com/assets/og-image.png
layout: provider
modified: '2026-11-01'
name: Assindo
nav: Providers
network: true
overview: 'Assindo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Phone Assistant, Communications, Software-as-a-Service, and Voice.


  Assindo''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.14
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/assindo-com/assindo-com-2026-12-08T193049.png
security:
- kind: domain-security
  name: Assindo Domain Security
  slug: assindo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: assindo-com
tags:
- Artificial Intelligence
- Phone Assistant
- Communications
- Software-as-a-Service
- Voice
website: https://assindo.com/
---
