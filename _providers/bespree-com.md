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
api_count: 1
apis:
- description: Bespree provides AI-powered job seeker tools but does not expose a public API.
  name: Bespree API
  slug: bespree-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/bespree-com/plans/bespree-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bespree-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bespree-com/changelog/bespree-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bespree-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/bespree-com/llms/bespree-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bespree-com-llms.txt
- group: other
  href: https://artifacts.apis.io/bespree-com/hosts/bespree-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bespree-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bespree-com/vendors/bespree-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bespree-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://bespree.com/changelog
- group: auth
  href: https://artifacts.apis.io/bespree-com/security/bespree-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bespree-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bespree.com/
- group: docs
  title: ''
  type: Documentation
  url: https://bespree.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://bespree.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bespree.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bespree.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://bespree.com/help
- group: commercial
  href: https://artifacts.apis.io/bespree-com/terms/bespree-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bespree-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bespree-com/privacy/bespree-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bespree-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bespree-com/eligibility/bespree-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bespree-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bespree-com/ai-preferences/bespree-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bespree-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bespree-com/data-license/bespree-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bespree-com-data-license.yml
created: '2026-11-02'
description: Bespree provides AI-powered tools for job seekers, including resume building, cover letter generation, interview practice, and local job search. The platform offers a free account with no credit card required, aiming to streamline the job application process through automation and personalization.
image: https://bespree.com/og-image.jpg
layout: provider
modified: '2026-11-02'
name: Bespree
nav: Providers
network: true
overview: 'Bespree is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Job Search, Resume Builder, and Cover Letter.


  Bespree''s developer surface includes changelog, documentation, pricing, support, and 14 more developer resources.'
plans:
- name: Bespree Plans Pricing
  plan_count: 2
  slug: bespree-com-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Bespree Rate Limits
  slug: bespree-com-rate-limits
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 19.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.65
  coverage:
    artifact_dirs: 17
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bespree Domain Security
  slug: bespree-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bespree-com
tags:
- Company
- Artificial Intelligence
- Job Search
- Resume Builder
- Cover Letter
website: https://bespree.com/
---
