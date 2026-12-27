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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/docketbird/llms/docketbird-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/docketbird-llms.txt
- group: agent
  href: https://artifacts.apis.io/docketbird/well-known/docketbird-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/docketbird-well-known.yml
- group: auth
  href: https://artifacts.apis.io/docketbird/security/docketbird-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docketbird-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.docketbird.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.docketbird.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.docketbird.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.docketbird.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.docketbird.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.docketbird.com/privacy_policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.docketbird.com/terms_of_use
- group: operate
  title: ''
  type: Support
  url: https://www.docketbird.com/contact
- group: commercial
  href: https://artifacts.apis.io/docketbird/terms/docketbird-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/docketbird-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/docketbird/privacy/docketbird-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/docketbird-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/docketbird/eligibility/docketbird-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/docketbird-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/docketbird/ai-preferences/docketbird-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/docketbird-ai-preferences.yml
coverage:
  checked: 2026-09-21
  detail: Documentation pages return 403 and no machine‑readable spec is available.
  evidence:
  - status: 403
    url: https://api.docketbird.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-21'
description: DocketBird provides a comprehensive platform for tracking federal and state court filings, deadlines, and documents. It integrates with all U.S. federal courts and over 7,000 state courts, offering automated calendaring, document delivery, and research tools. Users can start a 30‑day free trial, book demos, and access a searchable database of cases and court information, ensuring they never miss critical legal deadlines.
layout: provider
modified: '2026-09-21'
name: DocketBird
nav: Providers
network: true
overview: 'DocketBird is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal Tech, Court-Filing, Document Management, and Automation.


  DocketBird''s developer surface includes documentation, pricing, signup flow, support, and 11 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 17.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.61
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 17.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/docketbird/docketbird-2026-10-11T184716.png
security:
- kind: domain-security
  name: DocketBird Domain Security
  slug: docketbird-domain-security
  summary_line: TLSv1.2 · DMARC
slug: docketbird
tags:
- Company
- Legal Tech
- Court-Filing
- Document Management
- Automation
website: https://www.docketbird.com/
---
