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
  href: https://artifacts.apis.io/foresee-medical/hosts/foresee-medical-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foresee-medical-hosts.yml
- group: other
  href: https://artifacts.apis.io/foresee-medical/vendors/foresee-medical-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foresee-medical-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.foreseemed.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.foreseemed.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.foreseemed.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.foreseemed.com/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.foreseemed.com/blog
- group: auth
  href: https://artifacts.apis.io/foresee-medical/security/foresee-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foresee-medical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.foreseemed.com/
coverage:
  checked: '2026-12-02'
  detail: No public API documentation or machine‑readable contract was found on the provider's website.
  evidence:
  - status: 200
    url: https://www.foreseemed.com/
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: ForeSee Medical provides AI‑powered risk adjustment software that integrates with electronic health record (EHR) systems to identify, validate, and document chronic conditions in real time. The platform helps Medicare Advantage health plans, ACOs, and provider networks improve HCC coding accuracy, optimize RAF scores, and ensure compliance with CMS regulations while reducing administrative burden. Founded by a team with deep clinical and engineering expertise, ForeSee Medical combines natural‑language processing, predictive analytics, and a user‑friendly interface to transform value‑based care delivery.
image: http://static1.squarespace.com/static/5daddb33ee92bf44231c2fef/t/671011d13ff0af64d1089b9e/1729106385349/logo-fs2.png?format=1500w
layout: provider
modified: '2026-12-01'
name: ForeSee Medical
nav: Providers
network: true
overview: 'ForeSee Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Risk Adjustment, Artificial Intelligence, and Software.


  ForeSee Medical''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 11.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.42
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foresee-medical/foresee-medical-2026-12-08T210425.png
security:
- kind: domain-security
  name: ForeSee Medical Domain Security
  slug: foresee-medical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: foresee-medical
tags:
- Company
- Healthcare
- Risk Adjustment
- Artificial Intelligence
- Software
website: https://www.foreseemed.com/
---
