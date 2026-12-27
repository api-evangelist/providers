---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://workhelix.com/
- group: start
  title: ''
  type: Login
  url: https://app.workhelix.com/login
- group: company
  title: ''
  type: Careers
  url: https://workhelix.com/careers
- group: other
  title: ''
  type: Media
  url: https://workhelix.com/media
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://workhelix.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://workhelix.com/terms-of-service
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://workhelix.com/terms-of-use
- group: auth
  href: https://artifacts.apis.io/workhelix/security/workhelix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workhelix-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/workhelix/llms/workhelix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workhelix-llms.txt
- group: commercial
  href: https://artifacts.apis.io/workhelix/terms/workhelix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/workhelix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/workhelix/privacy/workhelix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/workhelix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/workhelix/eligibility/workhelix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/workhelix-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/workhelix/ai-preferences/workhelix-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/workhelix-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/workhelix/data-license/workhelix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/workhelix-data-license.yml
created: '2026-07-17'
description: Workhelix is an enterprise platform for measuring and growing the return on investment of AI initiatives. Its Nucleus product connects workforce data and AI usage history to rank AI opportunities by impact, identify high-performing superusers, surface adoption gaps, and estimate time and cost savings. The company was co-founded by economists Erik Brynjolfsson (Stanford) and Andrew McAfee (MIT) with CEO James Milin and research director Daniel Rock (Wharton), is backed by Bloomberg Beta, and serves enterprise customers including Autodesk, Nasdaq, and LogicMonitor. Workhelix publishes no public API or developer program as of July 2026.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/workhelix.png
layout: provider
modified: '2026-07-21'
name: Workhelix
nav: Providers
network: true
overview: Workhelix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Workforce Analytics, AI ROI, and Enterprise Software.
random_paper: 29
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 14.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.3
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.3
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
screenshot: https://apis.io/screenshots/workhelix/workhelix-2026-09-02T170934.png
security:
- kind: domain-security
  name: Workhelix Domain Security
  slug: workhelix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: workhelix
tags:
- Company
- Artificial Intelligence
- Workforce Analytics
- AI ROI
- Enterprise Software
- Productivity
- Task Analysis
website: https://workhelix.com/
---
