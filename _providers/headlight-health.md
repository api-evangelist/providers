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
  href: https://artifacts.apis.io/headlight-health/hosts/headlight-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/headlight-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/headlight-health/vendors/headlight-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/headlight-health-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://headlight.health/support/
- group: start
  title: ''
  type: GettingStarted
  url: https://my.headlight.health/get-started
- group: company
  title: ''
  type: Blog
  url: https://headlight.health/blog/
- group: auth
  href: https://artifacts.apis.io/headlight-health/security/headlight-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/headlight-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://headlight.health/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://headlight.health/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://headlight.health/terms-of-service/
coverage:
  checked: '2026-12-03'
  detail: Headlight Health provides mental health therapy services and does not expose a public API.
  evidence:
  - status: 200
    url: https://headlight.health
  reason: not-a-software-company
  state: none
created: '2026-12-03'
description: Headlight Health provides therapy and mental health services across the United States, offering psychiatry, medication management, interventional treatments such as Spravato®, TMS, and personalized care pathways. Founded by psychiatrists, the company aims to transform access to mental health care through data-driven, affordable, and patient‑centered solutions, supporting conditions like anxiety, depression, ADHD, and more.
image: https://headlight.health/wp-content/uploads/2023/12/header-banner.jpg
layout: provider
modified: '2026-12-03'
name: Headlight Health
nav: Providers
network: true
overview: 'Headlight Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Therapy, Psychiatry, Medication Management, Interventional Psychiatry, and Insurance In‑Network.


  Headlight Health''s developer surface includes support, getting-started guide, engineering blog, and 6 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 16.6
      score: 7.7
      weight: 0.15
    base: 11.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.61
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/headlight-health/headlight-health-2026-12-08T214025.png
security:
- kind: domain-security
  name: Headlight Health Domain Security
  slug: headlight-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: headlight-health
tags:
- Therapy
- Psychiatry
- Medication Management
- Interventional Psychiatry
- Insurance In‑Network
- Mental Health Services
website: https://headlight.health/
---
