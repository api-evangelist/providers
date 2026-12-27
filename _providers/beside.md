---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/beside/plans/beside-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beside-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.beside.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.beside.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.beside.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.beside.com/en/
- group: build
  title: ''
  type: Integrations
  url: https://www.beside.com/integrations
- group: start
  title: ''
  type: SignUp
  url: https://app.beside.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.beside.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.beside.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/beside/llms/beside-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beside-llms.txt
- group: auth
  href: https://artifacts.apis.io/beside/security/beside-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beside-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/beside/terms/beside-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beside-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beside/privacy/beside-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beside-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beside/eligibility/beside-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beside-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beside/ai-preferences/beside-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beside-ai-preferences.yml
created: '2026-07-17'
description: Beside (operated by Interface, Inc. / Heart Hands, Inc.) is an AI-powered business phone system built for contractors, field teams, and small-to-medium businesses. Its AI receptionist answers inbound calls 24/7, captures caller details, qualifies and routes leads, books appointments, and produces automatic call summaries and searchable transcripts, alongside team phone management, shared inboxes, roles and permissions, unlimited US/Canada calls and texts, spam blocking, and integrations with CRMs such as HubSpot, Attio, and Follow Up Boss (plus 7,000+ apps via Zapier). Beside advertises forthcoming compatibility with MCP clients such as Claude and ChatGPT, but publishes no public API today. Surfaced as a portfolio company of eqt-ventures.
image: https://beside.com/og/home.png
layout: provider
modified: '2026-07-18'
name: Beside
nav: Providers
network: true
overview: 'Beside is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software, Communications, Voice, and Artificial Intelligence.


  Beside''s developer surface includes pricing, engineering blog, support, signup flow, and 11 more developer resources.'
plans:
- name: Beside Plans Pricing
  plan_count: 2
  slug: beside-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 20.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.38
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 19.4
  provenance: null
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
screenshot: https://apis.io/screenshots/beside/beside-2026-07-25T202750.png
security:
- kind: domain-security
  name: Beside Domain Security
  slug: beside-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: beside
tags:
- Company
- Software
- Communications
- Voice
- Artificial Intelligence
- Receptionist
- Telephony
- Small Business
- CRM
website: https://www.beside.com
---
