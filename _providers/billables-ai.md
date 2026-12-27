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
artifact_total: 3
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://billables.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/billables-ai/plans/billables-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/billables-ai-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://billables.ai/
- group: company
  title: ''
  type: Blog
  url: https://billables.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://billables.ai/contact
- group: start
  title: ''
  type: SignUp
  url: https://accounts.billables.ai/sign-in
- group: start
  title: ''
  type: Login
  url: https://accounts.billables.ai/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://billables.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://billables.ai/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.billables.ai/
- group: auth
  href: https://artifacts.apis.io/billables-ai/security/billables-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/billables-ai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/billables-ai/terms/billables-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/billables-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/billables-ai/privacy/billables-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/billables-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/billables-ai/compliance/billables-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/billables-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/billables-ai/eligibility/billables-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/billables-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/billables-ai/ai-preferences/billables-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/billables-ai-ai-preferences.yml
created: '2026-07-17'
description: Billables AI is a San Francisco based legal technology company that builds AI-powered automatic time tracking software for lawyers, consultants, and professional services firms. Its platform passively captures billable activity as people work across the tools they already use — Microsoft 365, Outlook, Teams, Zoom, Adobe, and the Chrome and Edge browsers — then uses AI to draft time entries, assign the correct client and matter, and write narrative descriptions, learning and adapting to each user over time. Privacy is user-controlled, with only the individual able to view or edit their own time records before they are submitted. The company is venture-backed (Series A) and was surfaced through the Wing Venture Capital portfolio.
image: https://framerusercontent.com/images/nsz5D0hsKyQIo9jhHmmJconKKs.png
layout: provider
modified: '2026-07-18'
name: Billables Ai
nav: Providers
network: true
overview: 'Billables Ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Tech, Time Tracking, and Timekeeping.


  Billables Ai''s developer surface includes pricing, engineering blog, support, signup flow, and 12 more developer resources.'
plans:
- name: Billables Ai Plans Pricing
  plan_count: 3
  slug: billables-ai-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 21.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.35
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 21.3
  provenance: null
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
screenshot: https://apis.io/screenshots/billables-ai/billables-ai-2026-07-25T202942.png
security:
- kind: domain-security
  name: Billables Ai Domain Security
  slug: billables-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Billables Ai Trust Center
  slug: billables-ai-trust-center
  summary_line: trust center published
slug: billables-ai
tags:
- Company
- Legal
- Legal Tech
- Time Tracking
- Timekeeping
- Billing
- Artificial Intelligence
- Professional Services
- Productivity
website: https://billables.ai/
---
