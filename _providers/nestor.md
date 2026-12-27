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
- group: commercial
  href: https://artifacts.apis.io/nestor/plans/nestor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nestor-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/nestor/hosts/nestor-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nestor-hosts.yml
- group: other
  href: https://artifacts.apis.io/nestor/vendors/nestor-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nestor-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nestorup.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://nestorup.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://nestorup.com/blog/
- group: auth
  href: https://artifacts.apis.io/nestor/security/nestor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nestor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nestorup.com
coverage:
  checked: '2026-12-23'
  detail: The provider's website does not offer any public developer documentation or API reference.
  evidence:
  - status: 200
    url: https://nestorup.com
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Nestor provides an AI‑driven workforce intelligence platform that combines skills management, a talent marketplace, and autonomous AI agents to map employee competencies, identify skill gaps, and recommend personalized learning pathways. The solution helps organizations optimize talent development, improve internal mobility, and leverage data‑rich insights to align workforce capabilities with business goals, fostering a more agile and future‑ready enterprise environment.
image: https://nestorup.com/wp-content/uploads/2026/03/Nestor-Homepage.png
layout: provider
modified: '2026-12-23'
name: Nestor
nav: Providers
network: true
overview: 'Nestor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Workforce, Skills Management, Talent Marketplace, and Human Resources.


  Nestor''s developer surface includes pricing, engineering blog, and 6 more developer resources.'
plans:
- name: Nestor Plans Pricing
  plan_count: 0
  slug: nestor-plans-pricing
random_paper: 27
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.15
      facet: regulatory
      mean: 18.8
      score: 4.5
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.54
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nestor Domain Security
  slug: nestor-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nestor
tags:
- Artificial Intelligence
- Workforce
- Skills Management
- Talent Marketplace
- Human Resources
website: https://nestorup.com
---
