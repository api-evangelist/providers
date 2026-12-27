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
  href: https://artifacts.apis.io/safeshepherd/security/safeshepherd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/safeshepherd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://safeshepherd.com
- group: start
  title: ''
  type: GettingStarted
  url: https://safeshepherd.com/how
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.safeshepherd.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://safeshepherd.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://safeshepherd.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/safeshepherd/terms/safeshepherd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/safeshepherd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/safeshepherd/privacy/safeshepherd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/safeshepherd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/safeshepherd/eligibility/safeshepherd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/safeshepherd-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/safeshepherd/ai-preferences/safeshepherd-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/safeshepherd-ai-preferences.yml
created: '2026-07-17'
description: Safe Shepherd is a consumer privacy and identity-protection service that proactively removes an individual's personal information from the internet and from marketing and data-broker databases. It continuously scans public websites and private databases for a subscriber's personal data, sends real-time email alerts when records are found, and submits opt-out and deletion requests on the subscriber's behalf (with manual removal instructions where automated removal is not possible). Surfaced as a 500 Global portfolio company and profiled in the API Evangelist network; the public site is a consumer product with no developer/API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/safeshepherd.png
layout: provider
modified: '2026-07-21'
name: SafeShepherd
nav: Providers
network: true
overview: 'SafeShepherd is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Privacy, Identity Protection, Data Removal, and Data Brokers.


  SafeShepherd''s developer surface includes getting-started guide, signup flow, and 8 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.23
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/safeshepherd/safeshepherd-2026-09-02T154249.png
security:
- kind: domain-security
  name: SafeShepherd Domain Security
  slug: safeshepherd-domain-security
  summary_line: TLSv1.3 · DMARC
slug: safeshepherd
tags:
- Company
- Privacy
- Identity Protection
- Data Removal
- Data Brokers
- Consumer Security
- Personal Information
website: https://safeshepherd.com
---
