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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OECD Agentic Access
  operation_count: 6
  slug: oecd-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: The OECD provides programmatic access to OECD data through an application programming interface (API) based on the SDMX standard. These APIs are free of charge and are offered subject to your acceptan
  name: OECD Data API
  slug: oecd
- baseURL: https://sdmx.oecd.org/public/rest
  baseurl_source: declared
  description: The Data API from OECD — 2 operation(s) for data.
  name: OECD Data API
  slug: oecd-data-api
- baseURL: https://sdmx.oecd.org/public/rest
  baseurl_source: declared
  description: The Structure API from OECD — 4 operation(s) for structure.
  name: OECD Structure API
  slug: oecd-structure-api
artifact_total: 12
collections:
- collection_type: open
  name: OECD SDMX REST Data API
  slug: open-oecd-data-api
- collection_type: open
  name: OECD SDMX REST Data Structure API
  slug: open-oecd-structure-api
- collection_type: open
  name: OECD SDMX REST API
  slug: open-oecd
common:
- group: design
  href: https://artifacts.apis.io/oecd/rules/oecd-rules.yml
  title: ''
  type: Spectral
  url: rules/oecd-rules.yml
- group: design
  href: https://artifacts.apis.io/oecd/vocabulary/oecd-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oecd-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oecd/conformance/oecd-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oecd-conformance.yml
- group: other
  href: https://artifacts.apis.io/oecd/hosts/oecd-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oecd-hosts.yml
- group: build
  href: https://artifacts.apis.io/oecd/integrations/oecd-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/oecd-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/oecd/vendors/oecd-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oecd-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/oecd/plans/oecd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oecd-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oecd/rate-limits/oecd-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oecd-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oecd/finops/oecd-finops.yml
  title: ''
  type: FinOps
  url: finops/oecd-finops.yml
- group: agent
  href: https://artifacts.apis.io/oecd/agentic-access/oecd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oecd-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/oecd/security/oecd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oecd-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OECD
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/oecd
- group: company
  title: ''
  type: Website
  url: https://www.oecd.org/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oecd.org/termsandconditions/
- group: commercial
  href: https://artifacts.apis.io/oecd/terms/oecd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oecd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oecd/eligibility/oecd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oecd-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/oecd/data-license/oecd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oecd-data-license.yml
created: '2025-02-06'
description: The Organisation for Economic Co‑operation and Development (OECD) offers a suite of public data APIs that expose a wide range of economic, social and environmental statistics collected from its member countries. These APIs follow the SDMX (Statistical Data and Metadata eXchange) standard, providing machine‑readable access to datasets such as GDP, employment, education, trade and many other indicators. Access is free of charge under the OECD Terms and Conditions, and developers can integrate the data into applications, research tools, and dashboards to support analysis and policy making. The service is hosted on the sd​mx.oecd.org domain and includes both data and structure endpoints for querying values and metadata respectively.
finops:
- has_sources: false
  method: generated
  name: OECD Finops
  primary_unit: request
  service_category: API
  slug: oecd-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oecd.png
layout: provider
modified: '2026-04-28'
name: OECD
nav: Providers
network: true
overview: 'OECD publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Data API, Structure API, and 1 more. Tagged areas include Data, Statistics, Economics, and SDMX.


  The OECD catalog on APIs.io includes 1 Spectral governance ruleset.'
plans:
- name: OECD Plans Pricing
  plan_count: 3
  slug: oecd-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: OECD Rate Limits
  slug: oecd-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: OECD API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: oecd-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 28.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.94
  coverage:
    artifact_dirs: 24
    catalog_earned: 43.8
    catalog_earned_first_party: 0.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 48.7
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 27.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/oecd/oecd-2026-08-07T190012.png
security:
- kind: domain-security
  name: OECD Domain Security
  slug: oecd-domain-security
  summary_line: TLSv1.3 · DMARC
slug: oecd
tags:
- Data
- Statistics
- Economics
- SDMX
website: https://www.oecd.org/
---
