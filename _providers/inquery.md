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
api_count: 1
apis:
- description: InQuery provides a platform to retrieve medical records and bills for personal injury law firms via a web interface.
  name: InQuery API
  slug: inquery-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/inquery/plans/inquery-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inquery-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.inquery.ai/security/
- group: design
  href: https://artifacts.apis.io/inquery/conformance/inquery-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inquery-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inquery/llms/inquery-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inquery-llms.txt
- group: other
  href: https://artifacts.apis.io/inquery/hosts/inquery-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inquery-hosts.yml
- group: other
  href: https://artifacts.apis.io/inquery/vendors/inquery-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inquery-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inquery.ai/terms/
- group: auth
  title: ''
  type: Security
  url: https://www.inquery.ai/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inquery.ai/privacy/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.inquery.ai/get-started/
- group: company
  title: ''
  type: Blog
  url: https://www.inquery.ai/blog/
- group: auth
  href: https://artifacts.apis.io/inquery/security/inquery-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/inquery-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/inquery/security/inquery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inquery-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.inquery.ai/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.inquery.ai/mcp
  - status: 200
    url: https://www.inquery.ai/
  reason: partner-login
  state: gated
created: '2026-12-17'
description: InQuery retrieves medical records and bills for personal injury law firms, turning them into chronologies, specials, and demand drafts. The platform streamlines data collection, processing, and reporting, enabling attorneys to focus on case strategy while ensuring compliance and security.
image: https://www.inquery.ai/images/logos/inquery_emblem_resized.png
layout: provider
modified: '2026-12-17'
name: InQuery
nav: Providers
network: true
overview: 'InQuery is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal Tech, Medical Records, Data Retrieval, and Compliance.


  InQuery''s developer surface includes getting-started guide, engineering blog, and 12 more developer resources.'
plans:
- name: InQuery Plans Pricing
  plan_count: 1
  slug: inquery-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 12.1
      score: 19.0
      weight: 0.15
    base: 22.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.04
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 23.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: InQuery Domain Security
  slug: inquery-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: InQuery Trust Center
  slug: inquery-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: inquery
tags:
- Company
- Legal Tech
- Medical Records
- Data Retrieval
- Compliance
- Security
website: https://www.inquery.ai/
---
