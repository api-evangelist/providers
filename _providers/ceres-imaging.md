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
- group: other
  href: https://artifacts.apis.io/ceres-imaging/hosts/ceres-imaging-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ceres-imaging-hosts.yml
- group: other
  href: https://artifacts.apis.io/ceres-imaging/vendors/ceres-imaging-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ceres-imaging-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ceres.ai/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.ceresimaging.net/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ceres.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://ceres.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://ceres.ai/press
- group: company
  title: ''
  type: Blog
  url: https://ceres.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.ceresimaging.net/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ceresimaging
- group: auth
  href: https://artifacts.apis.io/ceres-imaging/security/ceres-imaging-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ceres-imaging-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ceresimaging.net
- group: commercial
  href: https://artifacts.apis.io/ceres-imaging/terms/ceres-imaging-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ceres-imaging-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ceres-imaging/privacy/ceres-imaging-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ceres-imaging-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ceres-imaging/eligibility/ceres-imaging-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ceres-imaging-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ceres-imaging/ai-preferences/ceres-imaging-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ceres-imaging-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ceres-imaging/data-license/ceres-imaging-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ceres-imaging-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.ceresimaging.net/mcp
  - status: 200
    url: https://www.ceresimaging.net
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: 'Ceres Imaging is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by lemnos-labs) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-10-22'
name: Ceres Imaging
nav: Providers
network: true
overview: 'Ceres Imaging is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Agribusiness, Sustainability, Insurance, Lending, and Farm Management.


  Ceres Imaging''s developer surface includes support, pricing, engineering blog, documentation, and 13 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.89
      facet: regulatory
      mean: 16.6
      score: 10.7
      weight: 0.15
    base: 13.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.97
  coverage:
    artifact_dirs: 14
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 37.5
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ceres-imaging/ceres-imaging-2026-11-03T123725.png
security:
- kind: domain-security
  name: Ceres Imaging Domain Security
  slug: ceres-imaging-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ceres-imaging
tags:
- Agribusiness
- Sustainability
- Insurance
- Lending
- Farm Management
- Risk Management
website: https://www.ceresimaging.net
---
