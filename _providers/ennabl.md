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
- description: AI‑driven platform for insurance brokers and carriers, automating data integration and policy workflows.
  name: ennabl API
  slug: ennabl-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/ennabl/plans/ennabl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ennabl-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ennabl/llms/ennabl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ennabl-llms.txt
- group: other
  href: https://artifacts.apis.io/ennabl/hosts/ennabl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ennabl-hosts.yml
- group: other
  href: https://artifacts.apis.io/ennabl/vendors/ennabl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ennabl-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://ennabl.ai/support/faq/pricing-for-new-customers
- group: auth
  href: https://artifacts.apis.io/ennabl/security/ennabl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ennabl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ennabl.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ennabl.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ennabl.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://ennabl.ai/support
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found on any discovered host.
  evidence:
  - status: 404
    url: https://ennabl.ai/openapi.json
  - status: 0
    url: https://api.ennabl.ai/openapi.json
  - status: 307
    url: https://app.ennabl.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Ennabl provides an AI‑driven platform for insurance brokers and carriers, automating data integration, policy renewal workflows, and analytics across agency networks. Their solution connects to agency management systems, CRM, e‑signature and carrier portals, delivering standardized data, loss‑run summaries, and automated renewal briefs to streamline underwriting and improve operational efficiency.
image: https://ennabl.ai/og/default.png
layout: provider
modified: '2026-12-01'
name: Ennabl
nav: Providers
network: true
overview: 'Ennabl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Artificial Intelligence, Automation, and Data Integration.


  Ennabl''s developer surface includes pricing, support, and 8 more developer resources.'
plans:
- name: Ennabl Plans Pricing
  plan_count: 1
  slug: ennabl-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 16.6
      score: 6.3
      weight: 0.15
    base: 15.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.35
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 14.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ennabl Domain Security
  slug: ennabl-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ennabl
tags:
- Company
- Insurance
- Artificial Intelligence
- Automation
- Data Integration
- Brokerage
website: https://ennabl.ai/
---
