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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/found-health/plans/found-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/found-health-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/found-health/llms/found-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/found-health-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joinfound.com/terms/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.joinfound.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joinfound.com/terms/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://joinfound.com/plans-and-pricing
- group: start
  title: ''
  type: Login
  url: https://clinic.joinfound.com/login
- group: company
  title: ''
  type: Blog
  url: https://joinfound.com/blog
- group: other
  href: https://artifacts.apis.io/found-health/hosts/found-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/found-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/found-health/vendors/found-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/found-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/found-health/security/found-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/found-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joinfound.com
created: '2026-12-01'
description: 'Found Health is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://cdn.prod.website-files.com/6ae0ce8654ce5f196a931e00/6b0df4d685a99552e9f45380_og-home.jpg
layout: provider
modified: '2026-12-01'
name: Found Health
nav: Providers
network: true
overview: 'Found Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hormone Therapy, Telehealth, Prescription Medication, Peptide Therapy, and Wellness.


  Found Health''s developer surface includes support, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: Found Health Plans Pricing
  plan_count: 5
  slug: found-health-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 18.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.87
  coverage:
    artifact_dirs: 9
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 17.3
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Found Health Domain Security
  slug: found-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: found-health
tags:
- Hormone Therapy
- Telehealth
- Prescription Medication
- Peptide Therapy
- Wellness
- Health Plans
website: https://joinfound.com
---
