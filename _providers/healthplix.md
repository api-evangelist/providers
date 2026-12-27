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
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: HealthPlix provides AI‑powered digital clinic solutions and an API for EMR, hospital management, pharmacy and patient mobile apps.
  name: HealthPlix API
  slug: healthplix-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/healthplix/llms/healthplix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/healthplix-llms.txt
- group: agent
  href: https://artifacts.apis.io/healthplix/well-known/healthplix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/healthplix-well-known.yml
- group: other
  href: https://artifacts.apis.io/healthplix/hosts/healthplix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/healthplix-hosts.yml
- group: other
  href: https://artifacts.apis.io/healthplix/vendors/healthplix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/healthplix-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.healthplix.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.healthplix.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.healthplix.com/portal/en/home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.healthplix.com/privacy-policy-patient-app
- group: commercial
  title: ''
  type: Pricing
  url: https://www.healthplix.com/pricing-1
- group: company
  title: ''
  type: Newsroom
  url: https://www.healthplix.com/news
- group: company
  title: ''
  type: Blog
  url: https://www.healthplix.com/blog
- group: auth
  href: https://artifacts.apis.io/healthplix/security/healthplix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healthplix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.healthplix.com
coverage:
  checked: '2026-12-03'
  detail: Main website renders via Wix and blocks direct spec discovery, providing no machine‑readable API contract.
  evidence:
  - status: 200
    url: https://www.healthplix.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-03'
description: HealthPlix Technologies Private Limited provides AI‑powered digital clinic solutions, including an EMR platform, hospital management, pharmacy and patient mobile apps. Based in Bengaluru, India, the company offers cloud‑based health records, secure data encryption, HIPAA compliance, and integrates with national health IDs such as ABHA. Their suite serves hospitals, clinics, pharma companies, and patients, emphasizing privacy, data security, and interoperability across healthcare providers.
layout: provider
modified: '2026-12-03'
name: HealthPlix Technologies Private Limited
nav: Providers
network: true
overview: 'HealthPlix Technologies Private Limited is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Electronic Health Records, and Digital Health.


  HealthPlix Technologies Private Limited''s developer surface includes support, pricing, engineering blog, and 10 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 13.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.05
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/healthplix/healthplix-2026-12-08T214058.png
security:
- kind: domain-security
  name: HealthPlix Technologies Private Limited Domain Security
  slug: healthplix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: healthplix
tags:
- Company
- Healthcare
- Electronic Health Records
- Digital Health
website: https://www.healthplix.com
---
