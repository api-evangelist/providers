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
  href: https://artifacts.apis.io/sentarahealthcare/hosts/sentarahealthcare-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sentarahealthcare-hosts.yml
- group: other
  href: https://artifacts.apis.io/sentarahealthcare/vendors/sentarahealthcare-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sentarahealthcare-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sentara.com/en/health-plans/company/policies/terms-of-use-and-disclaimer
- group: operate
  title: ''
  type: Support
  url: https://www.sentara.com/en/health-care/patient-guide/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sentara.com/en/health-care/policies-and-agreements/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sentara.com/en/health-plans/plans
- group: company
  title: ''
  type: Newsroom
  url: https://www.sentara.com/en/about-sentara/news
- group: start
  title: ''
  type: Login
  url: https://www.sentara.com/en/health-plans/members/signin
- group: auth
  href: https://artifacts.apis.io/sentarahealthcare/security/sentarahealthcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sentarahealthcare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sentara.com
coverage:
  checked: '2026-12-24'
  detail: Sentara Healthcare website has no developer portal or API documentation (404 on /en/developers).
  evidence:
  - status: 404
    url: https://www.sentara.com/en/developers
  reason: not-a-software-company
  state: none
created: '2026-12-21'
description: Sentara Healthcare is a nonprofit health system serving Virginia and North Carolina, operating more than 100 hospitals, urgent care centers, and specialty clinics. It provides a wide range of medical services, health plans, and patient portals, focusing on community health, quality care, and innovative digital tools for scheduling, billing, and telehealth.
image: https://shc-p-001.sitecorecontenthub.cloud/api/public/content/4d57a7e017df4c0cb74d0511ec40b109?v=472b2074
layout: provider
modified: '2026-12-21'
name: Sentara Healthcare
nav: Providers
network: true
overview: 'Sentara Healthcare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Non-Profit, Hospitals, and Digital Health.


  Sentara Healthcare''s developer surface includes support, pricing, and 8 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 13.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.67
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sentara Healthcare Domain Security
  slug: sentarahealthcare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sentarahealthcare
tags:
- Company
- Healthcare
- Non-Profit
- Hospitals
- Digital Health
website: https://sentara.com
---
