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
- group: commercial
  href: https://artifacts.apis.io/civops-io/plans/civops-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/civops-io-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/civops-io/hosts/civops-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/civops-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/civops-io/vendors/civops-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/civops-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://civops.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://civops.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://civops.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.civops.io/auth/login
- group: auth
  href: https://artifacts.apis.io/civops-io/security/civops-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/civops-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://civops.io/
- group: commercial
  href: https://artifacts.apis.io/civops-io/terms/civops-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/civops-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/civops-io/privacy/civops-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/civops-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/civops-io/eligibility/civops-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/civops-io-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/civops-io/data-license/civops-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/civops-io-data-license.yml
created: '2026-11-03'
description: 'civops-io is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://civops.io/opengraph-image?d523096d19ee879b
layout: provider
modified: '2026-11-03'
name: civops-io
nav: Providers
network: true
overview: 'civops-io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Manufacturing Software, AI Platform, Operational Analytics, and Contractor Management.


  civops-io''s developer surface includes pricing and 12 more developer resources.'
plans:
- name: civops-io Plans Pricing
  plan_count: 3
  slug: civops-io-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.28
  coverage:
    artifact_dirs: 12
    catalog_earned: 29.0
    catalog_earned_first_party: 12.0
    catalog_gap: 86.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 30.4
    operational_transparency: 0.0
  previous_composite: 17.3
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
security:
- kind: domain-security
  name: civops-io Domain Security
  slug: civops-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: civops-io
tags:
- Manufacturing Software
- AI Platform
- Operational Analytics
- Contractor Management
website: https://civops.io/
---
