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
  band: agent-ready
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
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.laxis.com
  baseurl_source: declared
  description: Laxis API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-05); not the provider's own document.
  name: Laxis API
  slug: laxis-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/laxis/plans/laxis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/laxis-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/laxis/rules/laxis-rules.yml
  title: ''
  type: Spectral
  url: rules/laxis-rules.yml
- group: design
  href: https://artifacts.apis.io/laxis/vocabulary/laxis-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/laxis-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/laxis/conformance/laxis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/laxis-conformance.yml
- group: agent
  href: https://artifacts.apis.io/laxis/llms/laxis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/laxis-llms.txt
- group: agent
  href: https://artifacts.apis.io/laxis/well-known/laxis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/laxis-well-known.yml
- group: other
  href: https://artifacts.apis.io/laxis/hosts/laxis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/laxis-hosts.yml
- group: other
  href: https://artifacts.apis.io/laxis/vendors/laxis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/laxis-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://help.laxis.com/security/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.laxis.com/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.laxis.com/whats-new/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.laxis.com/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.laxis.com/
- group: auth
  href: https://artifacts.apis.io/laxis/security/laxis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/laxis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.laxis.com/
- group: company
  title: ''
  type: Blog
  url: https://www.laxis.com/blog/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.laxis.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.laxis.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.laxis.com/privacy/
created: '2026-12-05'
description: Laxis provides AI-powered meeting transcription and note‑taking tools that turn spoken conversation into searchable, editable text in real time. Their platform includes a voice keyboard, AI‑driven dictation, and integrations for popular productivity apps, helping teams capture insights faster and reduce manual note‑taking. Laxis serves enterprises, sales, customer success, and developers with secure, multi‑device support across web, desktop, and mobile.
image: https://www.laxis.com/assets/og/laxis-hero-og.jpg
layout: provider
modified: '2026-12-05'
name: Laxis
nav: Providers
network: true
overview: 'Laxis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Meeting-Transcription, Voice-Keyboard, Productivity, and Enterprise.


  The Laxis catalog on APIs.io includes 1 Spectral governance ruleset.


  Laxis'' developer surface includes pricing, changelog, getting-started guide, documentation, engineering blog, and 14 more developer resources.'
plans:
- name: Laxis Plans Pricing
  plan_count: 4
  slug: laxis-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Laxis API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: laxis-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 33.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.66
  coverage:
    artifact_dirs: 16
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 12.2
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/laxis/laxis-2026-12-08T224039.png
security:
- kind: domain-security
  name: Laxis Domain Security
  slug: laxis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: laxis
tags:
- Artificial Intelligence
- Meeting-Transcription
- Voice-Keyboard
- Productivity
- Enterprise
website: https://www.laxis.com/
---
