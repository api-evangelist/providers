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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/sweep360-ai/hosts/sweep360-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sweep360-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sweep360.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sweep360.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sweep360
- group: auth
  href: https://artifacts.apis.io/sweep360-ai/security/sweep360-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sweep360-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sweep360.ai
- group: commercial
  href: https://artifacts.apis.io/sweep360-ai/terms/sweep360-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sweep360-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sweep360-ai/privacy/sweep360-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sweep360-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sweep360-ai/eligibility/sweep360-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sweep360-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sweep360-ai/ai-preferences/sweep360-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sweep360-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sweep360-ai/data-license/sweep360-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sweep360-ai-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.sweep360.ai
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: 'Sweep is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by homebrew) and added to the network as a stub for full-pipeline profiling.'
image: https://framerusercontent.com/assets/PxQEWrZl280liGKuMpmZ05N3rqo.png
layout: provider
modified: '2026-10-22'
name: Sweep
nav: Providers
network: true
overview: Sweep is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 28
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.22
  coverage:
    artifact_dirs: 11
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 30.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sweep360-ai/sweep360-ai-2026-11-03T144148.png
security:
- kind: domain-security
  name: Sweep Domain Security
  slug: sweep360-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sweep360-ai
tags:
- Company
website: https://www.sweep360.ai
---
