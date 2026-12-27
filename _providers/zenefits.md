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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API providing programmatic access to people, companies, locations, employments, compensation, time-off, paystubs, and journal data inside a Zenefits account. Authentication uses OAuth 2.0 with sc
  name: TriNet Zenefits REST API
  slug: rest-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/zenefits/security/zenefits-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zenefits-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zenefits
- group: company
  title: ''
  type: Website
  url: https://www.trinet.com/products/zenefits
- group: docs
  title: ''
  type: Documentation
  url: https://developers.zenefits.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zenefits.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://secure.zenefits.com/accounts/register
- group: operate
  title: ''
  type: Support
  url: https://help.zenefits.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.zenefits.com
- group: start
  title: ''
  type: TriNet API Portal
  url: https://apidocs.trinet.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trinet
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.zenefits.com/llms.txt
created: '2026-05-11'
description: TriNet Zenefits (formerly Zenefits) is an all-in-one cloud HR platform for small and medium-sized businesses, providing payroll, benefits administration, time and scheduling, hiring and onboarding, performance management, and compliance in a single system of record. Acquired by TriNet in 2022, the platform combines self-service HR software with optional advisory services. TriNet Zenefits exposes a REST API at https://api.zenefits.com for programmatic access to people, companies, employments, compensation, payroll, and time-off resources, secured via OAuth 2.0.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zenefits.png
layout: provider
modified: '2026-05-11'
name: TriNet Zenefits
nav: Providers
network: true
overview: 'TriNet Zenefits is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Human Resources, HRIS, Payroll, Benefits Administration, and Onboarding.


  TriNet Zenefits'' developer surface includes documentation, pricing, signup flow, support, and 7 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.49
      facet: regulatory
      mean: 18.8
      score: 8.9
      weight: 0.15
    base: 21.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.58
  coverage:
    artifact_dirs: 4
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 19.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zenefits/zenefits-2026-06-20T201818.png
security:
- kind: domain-security
  name: TriNet Zenefits Domain Security
  slug: zenefits-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zenefits
tags:
- Human Resources
- HRIS
- Payroll
- Benefits Administration
- Onboarding
- Time Tracking
website: https://www.trinet.com/products/zenefits
---
