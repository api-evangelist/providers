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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/25karats-com/llms/25karats-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/25karats-com-llms.txt
- group: other
  href: https://artifacts.apis.io/25karats-com/hosts/25karats-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/25karats-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/25karats-com/vendors/25karats-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/25karats-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.25karats.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.25karats.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.25karats.com/pricing-policy
- group: start
  title: ''
  type: Login
  url: https://www.25karats.com/login
- group: auth
  href: https://artifacts.apis.io/25karats-com/security/25karats-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/25karats-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://25karats.com/
- group: commercial
  href: https://artifacts.apis.io/25karats-com/terms/25karats-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/25karats-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/25karats-com/privacy/25karats-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/25karats-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/25karats-com/eligibility/25karats-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/25karats-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/25karats-com/data-license/25karats-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/25karats-com-data-license.yml
created: '2026-10-31'
description: '25karats-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://www.25karats.com/assets/homepage/og-home-1200x630-20336f34.jpg
layout: provider
modified: '2026-10-31'
name: 25karats-com
nav: Providers
network: true
overview: '25karats-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  25karats-com''s developer surface includes pricing and 12 more developer resources.'
plans:
- name: 25karats-com Plans Pricing
  plan_count: 0
  slug: 25karats-com-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.87
  coverage:
    artifact_dirs: 14
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 37.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/25karats-com/25karats-com-2026-12-08T090440.png
security:
- kind: domain-security
  name: 25karats-com Domain Security
  slug: 25karats-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 25karats-com
tags:
- Company
website: https://25karats.com/
---
