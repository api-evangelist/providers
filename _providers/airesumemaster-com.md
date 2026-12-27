---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API not documented; no machine‑readable contract discovered.
  name: AI Resume Master API
  slug: ai-resume-master-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/airesumemaster-com/plans/airesumemaster-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/airesumemaster-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/airesumemaster-com/well-known/airesumemaster-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/airesumemaster-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/airesumemaster-com/hosts/airesumemaster-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/airesumemaster-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://airesumemaster.com/en/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://airesumemaster.com/en/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://airesumemaster.com/en/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://airesumemaster.com/en/press
- group: company
  title: ''
  type: Blog
  url: https://airesumemaster.com/en/blog
- group: auth
  href: https://artifacts.apis.io/airesumemaster-com/security/airesumemaster-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airesumemaster-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://airesumemaster.com/
- group: commercial
  href: https://artifacts.apis.io/airesumemaster-com/terms/airesumemaster-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/airesumemaster-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/airesumemaster-com/privacy/airesumemaster-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airesumemaster-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/airesumemaster-com/eligibility/airesumemaster-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/airesumemaster-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/airesumemaster-com/ai-preferences/airesumemaster-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/airesumemaster-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/airesumemaster-com/data-license/airesumemaster-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/airesumemaster-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://airesumemaster.com/mcp
  - status: 200
    url: https://airesumemaster.com/
  reason: partner-login
  state: gated
created: '2026-11-01'
description: AI Resume Master provides an online resume builder platform that leverages artificial intelligence to help users create professional resumes, cover letters, and optimize them for applicant tracking systems. The service offers AI‑generated content, voice dictation, template selection, and tools for tailoring resumes to specific job roles, aiming to improve job seekers’ chances of landing interviews and offers.
image: https://airesumemaster.com/images/meta-1200x630.png
layout: provider
modified: '2026-11-01'
name: AI Resume Master
nav: Providers
network: true
overview: 'AI Resume Master is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Resume, Builder, and AI-Resume.


  AI Resume Master''s developer surface includes pricing, engineering blog, and 13 more developer resources.'
plans:
- name: AI Resume Master Plans Pricing
  plan_count: 2
  slug: airesumemaster-com-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 17.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.53
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/airesumemaster-com/airesumemaster-com-2026-12-08T092343.png
security:
- kind: domain-security
  name: AI Resume Master Domain Security
  slug: airesumemaster-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: airesumemaster-com
tags:
- Company
- Artificial Intelligence
- Resume
- Builder
- AI-Resume
- Job Search
website: https://airesumemaster.com/
---
