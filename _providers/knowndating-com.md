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
api_count: 1
apis:
- description: Known provides a dating platform API (details not publicly documented).
  name: Known API
  slug: known-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/knowndating-com/llms/knowndating-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knowndating-com-llms.txt
- group: other
  href: https://artifacts.apis.io/knowndating-com/hosts/knowndating-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/knowndating-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://known.com/terms
- group: operate
  title: ''
  type: Support
  url: https://known.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://known.com/privacy
- group: auth
  href: https://artifacts.apis.io/knowndating-com/security/knowndating-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knowndating-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.knowndating.com
- group: commercial
  href: https://artifacts.apis.io/knowndating-com/terms/knowndating-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/knowndating-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/knowndating-com/privacy/knowndating-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/knowndating-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/knowndating-com/eligibility/knowndating-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/knowndating-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/knowndating-com/ai-preferences/knowndating-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/knowndating-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/knowndating-com/data-license/knowndating-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/knowndating-com-data-license.yml
created: '2026-10-25'
description: 'Known is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by forerunner-ventures) and added to the network as a stub for full-pipeline profiling.'
image: https://known.com/og.jpg
layout: provider
modified: '2026-10-25'
name: Known
nav: Providers
network: true
overview: 'Known is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Known''s developer surface includes support and 11 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.97
  coverage:
    artifact_dirs: 13
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/knowndating-com/knowndating-com-2026-11-03T134454.png
security:
- kind: domain-security
  name: Known Domain Security
  slug: knowndating-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: knowndating-com
tags:
- Company
website: https://www.knowndating.com
---
