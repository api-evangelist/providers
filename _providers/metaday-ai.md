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
- description: API for MetaDay hiring platform, documented on developer portal
  name: MetaDay API
  slug: metaday-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/metaday-ai/plans/metaday-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metaday-ai-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.metaday.ai/privacy
- group: agent
  href: https://artifacts.apis.io/metaday-ai/llms/metaday-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metaday-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/metaday-ai/hosts/metaday-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/metaday-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/metaday-ai/vendors/metaday-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/metaday-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.metaday.ai/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.metaday.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.metaday.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.metaday.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.metaday.ai/press
- group: start
  title: ''
  type: Login
  url: https://www.metaday.ai/login
- group: company
  title: ''
  type: Blog
  url: https://www.metaday.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.metaday.ai/
- group: auth
  href: https://artifacts.apis.io/metaday-ai/security/metaday-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/metaday-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/metaday-ai/security/metaday-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metaday-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.metaday.ai/
created: '2026-11-18'
description: MetaDay provides an AI-powered recruiting platform that automates the hiring process from sourcing candidates to signed offers. Their solution includes AI-driven scouting, interview calling, negotiation, and decision-making tools, integrating with existing ATS systems. MetaDay emphasizes data privacy, GDPR compliance, and offers flexible pricing per seat, role, or hire. The platform targets enterprises, dental practices, and care groups, offering free trials and demos.
image: https://cdn.prod.website-files.com/63624c26b10aa24f7b15eff0/6ad3e62ab0501940c4021896_og_card_metaday_we_run_the_hire.png
layout: provider
modified: '2026-11-18'
name: MetaDay
nav: Providers
network: true
overview: 'MetaDay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Recruiting, Human Resources, Software-as-a-Service, and Hiring.


  MetaDay''s developer surface includes pricing, engineering blog, documentation, and 13 more developer resources.'
plans:
- name: MetaDay Plans Pricing
  plan_count: 4
  slug: metaday-ai-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 18.8
      score: 18.4
      weight: 0.15
    base: 23.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.15
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/metaday-ai/metaday-ai-2026-12-08T230852.png
security:
- kind: domain-security
  name: MetaDay Domain Security
  slug: metaday-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: MetaDay Trust Center
  slug: metaday-ai-trust-center
  summary_line: GDPR
slug: metaday-ai
tags:
- Artificial Intelligence
- Recruiting
- Human Resources
- Software-as-a-Service
- Hiring
website: https://www.metaday.ai/
---
