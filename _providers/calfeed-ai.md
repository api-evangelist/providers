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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/calfeed-ai/plans/calfeed-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/calfeed-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/calfeed-ai/llms/calfeed-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/calfeed-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/calfeed-ai/hosts/calfeed-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/calfeed-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/calfeed-ai/vendors/calfeed-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/calfeed-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://calfeed.ai/sign-in
- group: auth
  href: https://artifacts.apis.io/calfeed-ai/security/calfeed-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calfeed-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://calfeed.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://calfeed.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://calfeed.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://calfeed.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/calfeed-ai/terms/calfeed-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/calfeed-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/calfeed-ai/privacy/calfeed-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/calfeed-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/calfeed-ai/eligibility/calfeed-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/calfeed-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/calfeed-ai/ai-preferences/calfeed-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/calfeed-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/calfeed-ai/data-license/calfeed-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/calfeed-ai-data-license.yml
coverage:
  checked: '2026-11-03'
  detail: Documentation pages are rendered via JavaScript and provide no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://calfeed.ai/learn
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-03'
description: Calfeed is a calendar publishing web app that lets users paste schedules, upload PDFs, photos, or spreadsheets, and instantly generate shareable calendar links for Apple, Google, or Outlook. Built by founder Ryan Scherf, Calfeed aims to simplify broadcasting schedules to audiences, offering features like event validation, gap detection, and quick calendar feed generation.
image: https://calfeed.ai/about/opengraph-image-1v42b1?c11680ee7d439dd3
layout: provider
modified: '2026-11-03'
name: Calfeed
nav: Providers
network: true
overview: 'Calfeed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Calendar, Productivity, Scheduling, and Web App.


  Calfeed''s developer surface includes documentation and 14 more developer resources.'
plans:
- name: Calfeed Plans Pricing
  plan_count: 5
  slug: calfeed-ai-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 20.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.46
  coverage:
    artifact_dirs: 15
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/calfeed-ai/calfeed-ai-2026-12-08T195209.png
security:
- kind: domain-security
  name: Calfeed Domain Security
  slug: calfeed-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: calfeed-ai
tags:
- Calendar
- Productivity
- Scheduling
- Web App
website: https://calfeed.ai/
---
