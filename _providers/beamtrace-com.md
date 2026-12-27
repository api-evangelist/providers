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
api_count: 0
artifact_total: 1
common:
- group: docs
  title: ''
  type: Documentation
  url: https://help.beamtrace.com/
- group: agent
  href: https://artifacts.apis.io/beamtrace-com/llms/beamtrace-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beamtrace-com-llms.txt
- group: other
  href: https://artifacts.apis.io/beamtrace-com/hosts/beamtrace-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beamtrace-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/beamtrace-com/vendors/beamtrace-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beamtrace-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beamtrace.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beamtrace.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://beamtrace.com/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://community.beamtrace.com/c/whats-new/4
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/discourse/discourse-mcp#quick-start-release
- group: auth
  href: https://artifacts.apis.io/beamtrace-com/security/beamtrace-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beamtrace-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beamtrace.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://beamtrace.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://beamtrace.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://beamtrace.com/help
- group: operate
  title: ''
  type: Community
  url: https://community.beamtrace.com/
- group: commercial
  href: https://artifacts.apis.io/beamtrace-com/terms/beamtrace-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beamtrace-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beamtrace-com/privacy/beamtrace-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beamtrace-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beamtrace-com/eligibility/beamtrace-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beamtrace-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beamtrace-com/ai-preferences/beamtrace-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beamtrace-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/beamtrace-com/data-license/beamtrace-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beamtrace-com-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: No public OpenAPI or other machine‑readable contract was found despite probing the API host and documentation URLs.
  evidence:
  - status: error
    url: https://api.beamtrace.com/openapi.json
  - status: 404
    url: https://beamtrace.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: Beamtrace provides an AI brand visibility tracking platform that monitors how businesses appear in AI‑powered search results and conversational answers. It offers tools to measure visibility scores, track competitor mentions, analyze trends over time, and generate actionable insights for agencies, freelancers, startups, and enterprises seeking to understand and improve their presence in emerging AI search ecosystems.
layout: provider
modified: '2026-11-02'
name: Beamtrace
nav: Providers
network: true
overview: 'Beamtrace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Analytics, Brands, and Visibility.


  Beamtrace''s developer surface includes documentation, changelog, getting-started guide, pricing, engineering blog, and 15 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 22.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.92
  coverage:
    artifact_dirs: 15
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 51.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.9
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/beamtrace-com/beamtrace-com-2026-12-08T193848.png
security:
- kind: domain-security
  name: Beamtrace Domain Security
  slug: beamtrace-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: beamtrace-com
tags:
- Artificial Intelligence
- Marketing
- Analytics
- Brands
- Visibility
- Company
website: https://beamtrace.com/
---
