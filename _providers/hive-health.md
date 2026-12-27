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
  href: https://artifacts.apis.io/hive-health/plans/hive-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hive-health-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/hive-health/hosts/hive-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hive-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/hive-health/vendors/hive-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hive-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hive-health/security/hive-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hive-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ourhivehealth.com
- group: company
  title: ''
  type: About
  url: https://www.ourhivehealth.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.ourhivehealth.com/blogs
- group: start
  title: ''
  type: Login
  url: https://app.ourhivehealth.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ourhivehealth.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ourhivehealth.com/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/hivehealth
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ourhivehealth/
coverage:
  checked: '2026-12-16'
  detail: Hive Health (Hive Health Pte Ltd) sells HMO plans to Philippine SMEs through a member portal and HR dashboard at app.ourhivehealth.com; www.ourhivehealth.com links no developer portal, docs or API reference (/developers, /api and /openapi.json return 404), and api.ourhivehealth.com does not resolve in DNS.
  evidence:
  - status: 200
    url: https://www.ourhivehealth.com
  - status: 404
    url: https://www.ourhivehealth.com/developers
  - status: 404
    url: https://www.ourhivehealth.com/api
  - status: 404
    url: https://www.ourhivehealth.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Hive Health is a Y Combinator-backed digital health benefits company (Hive Health Pte Ltd) that provides easy-to-use, affordable, tech-enabled HMO (health maintenance organization) plans for small-medium enterprises and growing companies in the Philippines. Its plans cover teleconsults, mental health, maternity and medicine with MBL and ABL options, and members and HR teams use the Hive portal and HR dashboard to request Letters of Authorization, book teleconsults and annual physical exams, and add or terminate members. No public developer API or documentation is published on its site.
image: https://cdn.prod.website-files.com/629f687278497eaee9317422/658c2bda6b166e0e0ab8763c_hh-og.png
layout: provider
modified: '2026-12-16'
name: Hive Health
nav: Providers
network: true
overview: 'Hive Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Insurance, HMO, and Employee Benefits.


  Hive Health''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Hive Health Plans Pricing
  plan_count: 1
  slug: hive-health-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Hive Health Rate Limits
  slug: hive-health-rate-limits
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 16.6
      score: 9.2
      weight: 0.15
    base: 14.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.11
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.7
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - philippines
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hive Health Domain Security
  slug: hive-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hive-health
tags:
- Company
- Healthcare
- Health Insurance
- HMO
- Employee Benefits
- Insurtech
- Philippines
- Small Business
website: https://www.ourhivehealth.com
---
