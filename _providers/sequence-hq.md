---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Sequence Agentic Access
  operation_count: 20
  slug: sequence-hq-agentic-access
  summary_line: 20 operations · 9 acting
api_count: 1
apis:
- baseURL: https://eu.sequencehq.com
  baseurl_source: declared
  description: Recurring contract terms that generate invoices.
  name: Sequence Billing Schedules API
  slug: sequence-hq-billing-schedules-api
- baseURL: https://eu.sequencehq.com
  baseurl_source: declared
  description: Billable customer entities, contacts, and aliases.
  name: Sequence Customers API
  slug: sequence-hq-customers-api
- baseURL: https://eu.sequencehq.com
  baseurl_source: declared
  description: Invoice and credit note lifecycle.
  name: Sequence Invoices API
  slug: sequence-hq-invoices-api
- baseURL: https://eu.sequencehq.com
  baseurl_source: declared
  description: Product and price catalog.
  name: Sequence Products API
  slug: sequence-hq-products-api
- baseURL: https://eu.sequencehq.com
  baseurl_source: declared
  description: Quotes and quote analytics.
  name: Sequence Quotes API
  slug: sequence-hq-quotes-api
- baseURL: https://eu.sequencehq.com
  baseurl_source: declared
  description: Usage event ingestion, usage metrics, and seats.
  name: Sequence Usage API
  slug: sequence-hq-usage-api
artifact_total: 21
collections:
- collection_type: open
  name: Sequence Billing Schedules API
  slug: open-sequence-hq-billing-schedules-api
- collection_type: open
  name: Sequence Billing Schedules Customers API
  slug: open-sequence-hq-customers-api
- collection_type: open
  name: Sequence Billing Schedules Invoices API
  slug: open-sequence-hq-invoices-api
- collection_type: open
  name: Sequence Billing Schedules Products API
  slug: open-sequence-hq-products-api
- collection_type: open
  name: Sequence Billing Schedules Quotes API
  slug: open-sequence-hq-quotes-api
- collection_type: open
  name: Sequence Billing Schedules Usage API
  slug: open-sequence-hq-usage-api
- collection_type: open
  name: Sequence API
  slug: open-sequence-hq
common:
- group: other
  href: https://artifacts.apis.io/sequence-hq/capabilities/sequence-hq-capability-edges.yml
  title: Sequence Business Capability Map
  type: CapabilityMap
  url: capabilities/sequence-hq-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sequence-hq/agentic-access/sequence-hq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sequence-hq-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sequence-hq/security/sequence-hq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sequence-hq-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sequence-hq/authentication/sequence-hq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sequence-hq-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sequencehq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sequence-hq
- group: company
  title: ''
  type: Website
  url: https://www.sequencehq.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sequencehq.com
- group: commercial
  href: https://artifacts.apis.io/sequence-hq/plans/sequence-hq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sequence-hq-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sequence-hq/rate-limits/sequence-hq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sequence-hq-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sequence-hq/finops/sequence-hq-finops.yml
  title: ''
  type: FinOps
  url: finops/sequence-hq-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.sequencehq.com/blog
created: '2026-07-12'
description: Sequence is a usage-based billing, pricing, and revenue orchestration platform for B2B SaaS and other recurring-revenue businesses. It turns product usage and negotiated contract terms into automated billing schedules, invoices, credit notes, and quotes, backed by a metering engine for usage events and usage metrics, plus revenue recognition and integrations to ERP/CRM, tax, and payment providers. The REST API (production base https://eu.sequencehq.com) uses HTTP Basic authentication with a Client ID and Client Secret, date-based API versioning (for example sequence-version 2024-07-30), and signed webhooks for event notifications. A Sandbox environment (https://sandbox.sequencehq.com) mirrors production for testing.
finops:
- has_sources: true
  method: generated
  name: Sequence Finops
  primary_unit: ''
  service_category: Financial Operations and Billing
  slug: sequence-hq-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sequence-hq.png
layout: provider
mcp_servers:
- description: Remote MCP server at eu.sequencehq.com over HTTP.
  name: Sequence MCP Server
  slug: sequence-hq
modified: '2026-07-12'
name: Sequence
nav: Providers
network: true
overview: 'Sequence publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Billing Schedules API, Customers API, Invoices API, and 3 more. Tagged areas include Billing, Usage-Based Billing, Revenue Recognition, Metering, and Invoicing.


  The Sequence catalog on APIs.io includes 1 Spectral governance ruleset.


  Sequence''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Sequence Plans Pricing
  plan_count: 3
  slug: sequence-hq-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: Sequence Rate Limits
  slug: sequence-hq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Sequence API Rules
  rule_count: 67
  severity_counts:
    error: 59
    hint: 0
    info: 6
    warn: 2
  slug: sequence-hq-rules
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 17.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.46
  coverage:
    artifact_dirs: 19
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 0.0
    developer_ergonomics: 31.4
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 16.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sequence-hq/sequence-hq-2026-09-02T154939.png
security:
- kind: authentication
  name: Sequence Authentication
  slug: sequence-hq-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sequence Domain Security
  slug: sequence-hq-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sequence-hq
tags:
- Billing
- Usage-Based Billing
- Revenue Recognition
- Metering
- Invoicing
- Pricing
- Revenue Orchestration
- FinOps
website: https://www.sequencehq.com
---
