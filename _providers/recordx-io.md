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
- description: RecordX provides an API for accessing meeting recordings, transcriptions, and summaries. Documentation is hosted at https://recordx.io/docs.html but the page is a JavaScript shell, preventing machine-
  name: RecordX API
  slug: recordx-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/recordx-io/hosts/recordx-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recordx-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/recordx-io/vendors/recordx-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/recordx-io-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://recordx.io/register.html
- group: auth
  href: https://artifacts.apis.io/recordx-io/security/recordx-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recordx-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recordx.io/
- group: docs
  title: ''
  type: Documentation
  url: https://recordx.io/docs.html
- group: commercial
  title: ''
  type: Pricing
  url: https://recordx.io/pricing.html
- group: company
  title: ''
  type: Blog
  url: https://recordx.io/blog/index.html
- group: operate
  title: ''
  type: Support
  url: https://recordx.io/support.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://recordx.io/legal.html?doc=/assets/PRIVACY_POLICY.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://recordx.io/legal.html?doc=/assets/TERMS_OF_SERVICE.md
coverage:
  checked: '2026-11-22'
  detail: Documentation page https://recordx.io/docs.html is a JavaScript shell, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://recordx.io/docs.html
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: RecordX provides an AI-powered meeting recorder that captures audio from calls, video conferences, and in‑person discussions. It automatically transcribes speech in over 100 languages, generates summaries, and extracts action items. Users can access recordings via a web dashboard, mobile app, or Chrome extension, and integrate with tools like Zoom, Teams, Google Meet, and Outlook. The platform emphasizes privacy, offering secure storage and compliance features for enterprises and individuals alike.
image: https://recordx.io/og-cover.png
layout: provider
modified: '2026-11-22'
name: RecordX
nav: Providers
network: true
overview: 'RecordX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Meeting, Transcription, Productivity, and Software-as-a-Service.


  RecordX''s developer surface includes signup flow, documentation, pricing, engineering blog, support, and 6 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 16.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.6
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 15.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RecordX Domain Security
  slug: recordx-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: recordx-io
tags:
- Artificial Intelligence
- Meeting
- Transcription
- Productivity
- Software-as-a-Service
website: https://recordx.io/
---
