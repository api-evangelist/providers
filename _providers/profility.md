---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/profility/security/profility-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/profility-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://profility.com/
- group: company
  title: ''
  type: About
  url: https://profility.com/about/
- group: other
  title: ''
  type: Products
  url: https://profility.com/products/
- group: company
  title: ''
  type: Blog
  url: https://profility.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://profility.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://profility.com/profility-privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://dashboard.profility.com/
- group: commercial
  href: https://artifacts.apis.io/profility/plans/profility-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/profility-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/profility/rate-limits/profility-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/profility-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/profility/llms/profility-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/profility-llms.txt
- group: other
  href: https://artifacts.apis.io/profility/privacy/profility-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/profility-privacy-policy.yml
coverage:
  checked: '2026-08-26'
  detail: Profility ships its post-acute care platform only as two ASP.NET customer login applications (dashboard.profility.com, ranking.profility.com) which return clean 404s on every OpenAPI, GraphQL, MCP and agent-card path, and the company publishes no developer portal, API reference, SDK or pricing page anywhere on profility.com.
  evidence:
  - status: 404
    url: https://dashboard.profility.com/openapi.json
  - status: 404
    url: https://dashboard.profility.com/swagger/v1/swagger.json
  - status: 404
    url: https://dashboard.profility.com/.well-known/agent-card.json
  - status: 404
    url: https://ranking.profility.com/openapi.json
  - status: 404
    url: https://ranking.profility.com/graphql
  - status: 202
    url: https://profility.com/
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: Profility, Inc. is a Boston-based healthcare technology company whose AI-powered platform supports collaboration and decision-making across the post-acute care continuum. Its cloud platform combines large historical patient datasets with predictive analytics to build personalized care-planning profiles, predict rehabilitation success and readmission risk across post-acute settings, and guide placement and referral decisions between hospitals, skilled nursing facilities, home health, behavioral health and dialysis providers. Its PReP Authorize product automates prior authorization and concurrent review for managed-care patients, covering managed-care contract intelligence, denial reduction and audit preparedness. Profility markets analytical reporting that scores post-acute providers and maps local market position for referral-pattern optimization. The company reports deployment across 500+ facilities. Profility ships its platform as an end-user web application; it publishes
  no public developer program, API reference or machine-readable specification.
layout: provider
modified: '2026-08-26'
name: Profility
nav: Providers
network: true
overview: 'Profility is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Health IT, Post-Acute Care, Artificial Intelligence, and Predictive Analytics.


  Profility''s developer surface includes engineering blog, support, and 10 more developer resources.'
plans:
- name: Profility Plans Pricing
  plan_count: 0
  slug: profility-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Profility Rate Limits
  slug: profility-rate-limits
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 12.1
      score: 0.8
      weight: 0.15
    base: 7.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.75
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/profility/profility-2026-09-02T152123.png
security:
- kind: domain-security
  name: Profility Domain Security
  slug: profility-domain-security
  summary_line: TLSv1.3 · DMARC
slug: profility
tags:
- Healthcare
- Health IT
- Post-Acute Care
- Artificial Intelligence
- Predictive Analytics
- Care Coordination
- Prior Authorization
- Revenue Cycle Management
website: https://profility.com/
---
