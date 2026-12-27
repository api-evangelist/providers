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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Greybeam provides Snowflake cost optimization powered by DuckDB, routing eligible queries to DuckDB while keeping others on Snowflake.
  name: Greybeam API
  slug: greybeam-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/greybeam/plans/greybeam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/greybeam-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/greybeam/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/greybeam/llms/greybeam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/greybeam-llms.txt
- group: other
  href: https://artifacts.apis.io/greybeam/hosts/greybeam-hosts.yml
  title: ''
  type: Hosts
  url: hosts/greybeam-hosts.yml
- group: other
  href: https://artifacts.apis.io/greybeam/vendors/greybeam-vendors.yml
  title: ''
  type: Vendors
  url: vendors/greybeam-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.greybeam.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.greybeam.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.greybeam.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.greybeam.ai/blog
- group: auth
  href: https://artifacts.apis.io/greybeam/security/greybeam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greybeam-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.greybeam.ai/
- group: commercial
  href: https://artifacts.apis.io/greybeam/terms/greybeam-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/greybeam-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/greybeam/privacy/greybeam-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/greybeam-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/greybeam/eligibility/greybeam-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/greybeam-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/greybeam/ai-preferences/greybeam-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/greybeam-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/greybeam/data-license/greybeam-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/greybeam-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: The provider's website returns a JavaScript shell with no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.greybeam.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-29'
description: Greybeam provides Snowflake cost optimization powered by DuckDB, routing eligible queries to DuckDB while keeping others on Snowflake. It claims to reduce compute costs by up to 86% on average without requiring data migration, offering a seamless integration for BI tools and data teams. Founded in 2024 in San Francisco, the company focuses on query routing, Apache Iceberg support, and improving overall data warehouse efficiency.
image: https://www.greybeam.ai/assets/greybeam_preview_img.png
layout: provider
modified: '2026-10-29'
name: Greybeam
nav: Providers
network: true
overview: 'Greybeam is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Snowflake, DuckDB, Cost Optimization, and Data Engineering.


  Greybeam''s developer surface includes pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Greybeam Plans Pricing
  plan_count: 5
  slug: greybeam-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 21.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.69
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/greybeam/greybeam-2026-11-03T133055.png
security:
- kind: domain-security
  name: Greybeam Domain Security
  slug: greybeam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: greybeam
tags:
- Company
- Snowflake
- DuckDB
- Cost Optimization
- Data Engineering
website: https://www.greybeam.ai/
---
