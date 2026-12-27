---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: API for NoCodeCSV platform, providing endpoints for CSV analysis and data insights.
  name: NoCodeCSV API
  slug: nocodecsv-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/nocodecsv-com/plans/nocodecsv-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nocodecsv-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/nocodecsv-com/llms/nocodecsv-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nocodecsv-com-llms.txt
- group: other
  href: https://artifacts.apis.io/nocodecsv-com/hosts/nocodecsv-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nocodecsv-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nocodecsv-com/vendors/nocodecsv-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nocodecsv-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nocodecsv.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nocodecsv.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://nocodecsv.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://nocodecsv.com/blog
- group: auth
  href: https://artifacts.apis.io/nocodecsv-com/security/nocodecsv-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nocodecsv-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nocodecsv.com/
created: '2026-11-19'
description: NoCodeCSV provides a free, browser‑based AI‑powered platform that lets anyone upload CSV or Excel files and ask natural‑language questions about the data. The service parses files client‑side, sends only text snippets to a large language model for analysis, and returns instant insights, charts, and summaries without requiring any coding, SQL, or Python knowledge. It offers a free tier with three daily analyses and paid plans for unlimited use, targeting non‑technical users, marketers, analysts, and small businesses seeking quick data exploration.
image: https://nocodecsv.com/og-image.png
layout: provider
modified: '2026-11-19'
name: NoCodeCSV
nav: Providers
network: true
overview: 'NoCodeCSV is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Data Analysis, No-Code, and CSV.


  NoCodeCSV''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
plans:
- name: NoCodeCSV Plans Pricing
  plan_count: 3
  slug: nocodecsv-com-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 17.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.35
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NoCodeCSV Domain Security
  slug: nocodecsv-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nocodecsv-com
tags:
- Company
- Artificial Intelligence
- Data Analysis
- No-Code
- CSV
- Excel
website: https://nocodecsv.com/
---
