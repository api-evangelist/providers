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
- group: commercial
  href: https://artifacts.apis.io/handoff/plans/handoff-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/handoff-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://handoff.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.handoff.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.handoff.ai/sign-up/
- group: start
  title: ''
  type: Login
  url: https://app.handoff.ai/login/
- group: operate
  title: ''
  type: Support
  url: https://help.handoff.ai
- group: company
  title: ''
  type: Blog
  url: https://www.handoff.ai/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://handoff.featurebase.app/roadmap
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.handoff.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.handoff.ai/privacy-policy
- group: agent
  href: https://artifacts.apis.io/handoff/llms/handoff-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/handoff-llms.txt
- group: auth
  href: https://artifacts.apis.io/handoff/security/handoff-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/handoff-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/handoff/terms/handoff-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/handoff-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/handoff/privacy/handoff-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/handoff-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/handoff/eligibility/handoff-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/handoff-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/handoff/ai-preferences/handoff-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/handoff-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/handoff/data-license/handoff-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/handoff-data-license.yml
created: '2026-07-17'
description: Handoff is an AI-native construction management and estimating platform built for residential contractors — remodelers, home builders, handymen, and trade contractors. It handles estimating, AI takeoffs, proposals, project management, scheduling, CRM, change orders, invoicing, and financial management end-to-end, generating detailed, localized estimates in seconds from descriptions, photos, drawings, or voice. Built by 1build and backed by Initialized Capital, Greycroft, Y Combinator, and Masco Ventures, Handoff serves 10,000+ monthly active users managing billions in annualized residential construction projects. Handoff does not currently expose a public developer API; it offers a Zapier integration for connected workflows, with an API on its public roadmap.
image: https://www.handoff.ai/favicon.ico
layout: provider
modified: '2026-07-19'
name: Handoff
nav: Providers
network: true
overview: 'Handoff is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Construction Management, Estimating, and Takeoffs.


  Handoff''s developer surface includes pricing, signup flow, support, engineering blog, and 13 more developer resources.'
plans:
- name: Handoff Plans Pricing
  plan_count: 4
  slug: handoff-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 20.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.85
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 19.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/handoff/handoff-2026-07-25T220640.png
security:
- kind: domain-security
  name: Handoff Domain Security
  slug: handoff-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: handoff
tags:
- Company
- Construction
- Construction Management
- Estimating
- Takeoffs
- Contractors
- Artificial Intelligence
- Project Management
- CRM
- Field Service Management
website: https://handoff.ai/
---
