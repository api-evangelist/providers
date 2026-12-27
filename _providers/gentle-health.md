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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/gentle-health/plans/gentle-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gentle-health-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/gentle-health/llms/gentle-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gentle-health-llms.txt
- group: other
  href: https://artifacts.apis.io/gentle-health/hosts/gentle-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gentle-health-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://gentle.health/guides/how-to-inject
- group: auth
  href: https://artifacts.apis.io/gentle-health/security/gentle-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gentle-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gentle.health
- group: company
  title: ''
  type: Blog
  url: https://gentle.health/blog
- group: start
  title: ''
  type: SignUp
  url: https://gentle.health/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gentle.health/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gentle.health/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gentlehealthclinic/
created: '2026-12-16'
description: Gentle Health is a Y Combinator-backed (Fall 2025) telehealth clinic based in Austin, Texas that offers doctor-guided GLP-1 weight management. Patients complete an online intake, request care online, by written message or by video visit, and a state-licensed physician decides whether to prescribe compounded semaglutide or tirzepatide injections or brand-name GLP-1s such as Zepbound and Wegovy, with medication shipped from licensed U.S. pharmacies; it has also added hair-loss treatment. The company publishes a consumer website and blog; no public developer API or documentation was found on its site.
image: https://gentle.health/og_share.png
layout: provider
modified: '2026-12-16'
name: Gentle Health
nav: Providers
network: true
overview: 'Gentle Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Weight Loss, and GLP-1.


  Gentle Health''s developer surface includes documentation, engineering blog, signup flow, and 8 more developer resources.'
plans:
- name: Gentle Health Plans Pricing
  plan_count: 2
  slug: gentle-health-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Gentle Health Rate Limits
  slug: gentle-health-rate-limits
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 16.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.38
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.5
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Gentle Health Domain Security
  slug: gentle-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gentle-health
tags:
- Company
- Healthcare
- Telehealth
- Weight Loss
- GLP-1
- Pharmacy
- Consumer Health
website: https://gentle.health
---
