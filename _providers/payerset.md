---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Payerset Agentic Access
  operation_count: 13
  slug: payerset-agentic-access
  summary_line: 13 operations
api_count: 1
apis:
- baseURL: https://api.payerset.com
  baseurl_source: declared
  description: Billing code classification, categorization, and code type reference data.
  name: Payerset Billing Codes API
  slug: payerset-billing-codes-api
- baseURL: https://api.payerset.com
  baseurl_source: declared
  description: Hospital price transparency machine-readable file discovery (hospitals, systems, payers).
  name: Payerset Hospital MRF API
  slug: payerset-hospital-mrf-api
- baseURL: https://api.payerset.com
  baseurl_source: declared
  description: Payer reference metadata and payer listings.
  name: Payerset Payers API
  slug: payerset-payers-api
- baseURL: https://api.payerset.com
  baseurl_source: declared
  description: Provider (NPI), organization, and tax identification (TIN) reference metadata and mappings.
  name: Payerset Providers API
  slug: payerset-providers-api
- baseURL: https://api.payerset.com
  baseurl_source: declared
  description: Payer-provider negotiated rate lookups from Transparency in Coverage MRFs.
  name: Payerset Rates API
  slug: payerset-rates-api
artifact_total: 19
collections:
- collection_type: open
  name: Payerset Data Lake Billing Codes API
  slug: open-payerset-billing-codes-api
- collection_type: open
  name: Payerset Data Lake Billing Codes Hospital MRF API
  slug: open-payerset-hospital-mrf-api
- collection_type: open
  name: Payerset Data Lake Billing Codes Payers API
  slug: open-payerset-payers-api
- collection_type: open
  name: Payerset Data Lake Billing Codes Providers API
  slug: open-payerset-providers-api
- collection_type: open
  name: Payerset Data Lake Billing Codes Rates API
  slug: open-payerset-rates-api
- collection_type: open
  name: Payerset Data Lake API
  slug: open-payerset
common:
- group: other
  href: https://artifacts.apis.io/payerset/capabilities/payerset-capability-edges.yml
  title: Payerset Business Capability Map
  type: CapabilityMap
  url: capabilities/payerset-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/payerset/agentic-access/payerset-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/payerset-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/payerset/security/payerset-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payerset-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/payerset/authentication/payerset-authentication.yml
  title: ''
  type: Authentication
  url: authentication/payerset-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/payerset
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/payerset
- group: company
  title: ''
  type: Website
  url: https://www.payerset.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.payerset.com
- group: commercial
  href: https://artifacts.apis.io/payerset/plans/payerset-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/payerset-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/payerset/rate-limits/payerset-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/payerset-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/payerset/finops/payerset-finops.yml
  title: ''
  type: FinOps
  url: finops/payerset-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.payerset.com/insights/
created: '2026-06-21'
description: Payerset is a healthcare price transparency data company that parses every payer Transparency in Coverage (TiC) machine-readable file and compliant hospital MRF each quarter, enriches negotiated rates with provider, payer, and claims metadata, and delivers it as analytics-ready datasets. The Payerset Data Lake API exposes payer-provider negotiated rate lookups, NPI/TIN provider mapping, billing-code classification, and hospital MRF discovery via a REST API authenticated with an x-api-key header.
finops:
- has_sources: true
  method: generated
  name: Payerset Finops
  primary_unit: ''
  service_category: Analytics
  slug: payerset-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/payerset.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tpi.payerset.com over HTTP.
  name: Payerset MCP Server
  slug: payerset
modified: '2026-06-21'
name: Payerset
nav: Providers
network: true
overview: 'Payerset publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Billing Codes API, Hospital MRF API, Payers API, and 2 more. Tagged areas include Healthcare, Price Transparency, Negotiated Rates, Machine-Readable Files, and Payer Data.


  The Payerset catalog on APIs.io includes 1 Spectral governance ruleset.


  Payerset''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Payerset Plans Pricing
  plan_count: 2
  slug: payerset-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: Payerset Rate Limits
  slug: payerset-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Payerset API Rules
  rule_count: 65
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 3
  slug: payerset-rules
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 12.1
      score: 6.3
      weight: 0.15
    base: 29.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.86
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 54.5
    developer_ergonomics: 24.4
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 28.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/payerset/payerset-2026-08-07T191632.png
security:
- kind: authentication
  name: Payerset Authentication
  slug: payerset-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Payerset Domain Security
  slug: payerset-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: payerset
tags:
- Healthcare
- Price Transparency
- Negotiated Rates
- Machine-Readable Files
- Payer Data
website: https://www.payerset.com
---
