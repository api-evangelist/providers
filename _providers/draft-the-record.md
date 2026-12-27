---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/draft-the-record/plans/draft-the-record-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/draft-the-record-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/draft-the-record/conformance/draft-the-record-conformance.yml
  title: ''
  type: Conformance
  url: conformance/draft-the-record-conformance.yml
- group: other
  href: https://artifacts.apis.io/draft-the-record/hosts/draft-the-record-hosts.yml
  title: ''
  type: Hosts
  url: hosts/draft-the-record-hosts.yml
- group: other
  href: https://artifacts.apis.io/draft-the-record/vendors/draft-the-record-vendors.yml
  title: ''
  type: Vendors
  url: vendors/draft-the-record-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.drafttherecord.com/offline-mode/setup/
- group: auth
  href: https://artifacts.apis.io/draft-the-record/security/draft-the-record-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/draft-the-record-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.drafttherecord.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.drafttherecord.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.drafttherecord.com/transcribers#pricing
- group: operate
  title: ''
  type: Support
  url: https://www.drafttherecord.com/contact-us
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.drafttherecord.com/
- group: company
  title: ''
  type: About
  url: https://www.drafttherecord.com/about-us
- group: company
  title: ''
  type: Careers
  url: https://www.drafttherecord.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.drafttherecord.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.drafttherecord.com/privacy-policy
created: '2026-12-15'
description: DraftTheRecord (DraftTheRecord AI, operated by Sterling Labs, Inc., San Francisco; Y Combinator-backed) builds AI transcription software for court reporting professionals. For stenographers it takes steno translation and audio and scopes it into a ready-to-proof transcript that returns to CAT software such as Eclipse, CaseCAT, StenoCAT, DigiCAT and ProCAT, fixing drops, misstrokes, mistranslates, untranslates and speaker crosstalk; it also serves transcriptionists and digital reporters with AI rough drafts, offline-mode capture and personalized formatting. No public developer API is advertised on its site or docs.
image: https://docs.drafttherecord.com/favicon.svg
layout: provider
modified: '2026-12-15'
name: DraftTheRecord
nav: Providers
network: true
overview: 'DraftTheRecord is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Transcription, Court Reporting, and Legal Tech.


  DraftTheRecord''s developer surface includes getting-started guide, documentation, pricing, support, and 11 more developer resources.'
plans:
- name: DraftTheRecord Plans Pricing
  plan_count: 5
  slug: draft-the-record-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: DraftTheRecord Rate Limits
  slug: draft-the-record-rate-limits
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.26
      facet: regulatory
      mean: 15.1
      score: 16.8
      weight: 0.15
    base: 23.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.86
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.8
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DraftTheRecord Domain Security
  slug: draft-the-record-domain-security
  summary_line: TLSv1.3 · DMARC
slug: draft-the-record
tags:
- Company
- Artificial Intelligence
- Transcription
- Court Reporting
- Legal Tech
- Speech Recognition
- Y Combinator
website: https://www.drafttherecord.com/
---
