---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: Datafold Agentic Access
  operation_count: 52
  slug: datafold-agentic-access
  summary_line: 52 operations · 29 acting
api_count: 1
apis:
- baseURL: https://app.datafold.com/api/v1/
  baseurl_source: declared
  description: The Audit Logs API from Datafold — 1 operation(s) for audit logs.
  name: Datafold Audit Logs API
  slug: datafold-audit-logs-api
- baseURL: https://app.datafold.com/api/v1/
  baseurl_source: declared
  description: The bi_added API from Datafold — 6 operation(s) for bi_added.
  name: Datafold Bi Added API
  slug: datafold-bi-added-api
- baseURL: https://app.datafold.com/api/v1/
  baseurl_source: declared
  description: The BI API from Datafold — 15 operation(s) for bi.
  name: Datafold BI API
  slug: datafold-bi-api
- baseURL: https://app.datafold.com/api/v1/
  baseurl_source: declared
  description: The bi_deleted API from Datafold — 1 operation(s) for bi_deleted.
  name: Datafold Bi Deleted API
  slug: datafold-bi-deleted-api
- baseURL: https://app.datafold.com/api/v1/
  baseurl_source: declared
  description: The bi_modified API from Datafold — 6 operation(s) for bi_modified.
  name: Datafold Bi Modified API
  slug: datafold-bi-modified-api
- baseURL: https://app.datafold.com/api/v1/
  baseurl_source: declared
  description: The bolt API from Datafold — 1 operation(s) for bolt.
  name: Datafold Bolt API
  slug: datafold-bolt-api
- baseURL: https://app.datafold.com/api/v1/
  baseurl_source: declared
  description: The CI API from Datafold — 3 operation(s) for ci.
  name: Datafold CI API
  slug: datafold-ci-api
- baseURL: https://app.datafold.com/api/v1/
  baseurl_source: declared
  description: The Data diffs API from Datafold — 5 operation(s) for data diffs.
  name: Datafold Data diffs API
  slug: datafold-data-diffs-api
- baseURL: https://app.datafold.com/api/v1/
  baseurl_source: declared
  description: The data_source_added API from Datafold — 1 operation(s) for data_source_added.
  name: Datafold Data Source Added API
  slug: datafold-data-source-added-api
- baseURL: https://app.datafold.com/api/v1/
  baseurl_source: declared
  description: The Data sources API from Datafold — 7 operation(s) for data sources.
  name: Datafold Data sources API
  slug: datafold-data-sources-api
- baseURL: https://app.datafold.com/api/v1/
  baseurl_source: declared
  description: The diff_created API from Datafold — 1 operation(s) for diff_created.
  name: Datafold Diff Created API
  slug: datafold-diff-created-api
- baseURL: https://app.datafold.com/api/v1/
  baseurl_source: declared
  description: The Explore API from Datafold — 4 operation(s) for explore.
  name: Datafold Explore API
  slug: datafold-explore-api
- baseURL: https://app.datafold.com/api/v1/
  baseurl_source: declared
  description: The Monitors API from Datafold — 11 operation(s) for monitors.
  name: Datafold Monitors API
  slug: datafold-monitors-api
artifact_total: 37
collections:
- collection_type: open
  name: Datafold Audit Logs API
  slug: open-datafold-audit-logs-api
- collection_type: open
  name: Datafold Audit Logs bi_added API
  slug: open-datafold-bi-added-api
- collection_type: open
  name: Datafold Audit Logs BI API
  slug: open-datafold-bi-api
- collection_type: open
  name: Datafold Audit Logs bi_deleted API
  slug: open-datafold-bi-deleted-api
- collection_type: open
  name: Datafold Audit Logs bi_modified API
  slug: open-datafold-bi-modified-api
- collection_type: open
  name: Datafold Audit Logs bolt API
  slug: open-datafold-bolt-api
- collection_type: open
  name: Datafold Audit Logs CI API
  slug: open-datafold-ci-api
- collection_type: open
  name: Datafold Audit Logs Data diffs API
  slug: open-datafold-data-diffs-api
- collection_type: open
  name: Datafold Audit Logs data_source_added API
  slug: open-datafold-data-source-added-api
- collection_type: open
  name: Datafold Audit Logs Data sources API
  slug: open-datafold-data-sources-api
- collection_type: open
  name: Datafold Audit Logs diff_created API
  slug: open-datafold-diff-created-api
- collection_type: open
  name: Datafold Audit Logs Explore API
  slug: open-datafold-explore-api
- collection_type: open
  name: Datafold Audit Logs Monitors API
  slug: open-datafold-monitors-api
common:
- group: other
  href: https://artifacts.apis.io/datafold/capabilities/datafold-capability-edges.yml
  title: Datafold Business Capability Map
  type: CapabilityMap
  url: capabilities/datafold-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/datafold/agentic-access/datafold-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/datafold-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/datafold/security/datafold-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/datafold-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/datafold/security/datafold-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datafold-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/datafold/authentication/datafold-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datafold-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.datafold.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.datafold.com
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/datafold
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/datafold/
- group: company
  title: ''
  type: Blog
  url: https://www.datafold.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.datafold.com/contact-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.datafold.com
- group: other
  title: ''
  type: X
  url: https://x.com/datafoldcom
- group: commercial
  href: https://artifacts.apis.io/datafold/plans/datafold-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datafold-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/datafold/rate-limits/datafold-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/datafold-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/datafold/finops/datafold-finops.yml
  title: ''
  type: FinOps
  url: finops/datafold-finops.yml
created: '2026-06-13'
description: Datafold is a data reliability platform providing a REST API for running data diffs, monitoring column-level lineage, validating data pipelines, and detecting data regressions before deployment. It supports CI/CD integration, automated anomaly detection, schema change alerts, and cross-database comparison across major cloud data warehouses.
examples:
- key_count: 5
  name: Datafold Examples
  slug: datafold-examples
finops:
- has_sources: false
  method: generated
  name: Datafold Finops
  primary_unit: ''
  service_category: ''
  slug: datafold-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/datafold.png
json_schemas:
- name: Datafold API Schemas
  property_count: 0
  slug: datafold-schemas
jsonld:
- class_count: 21
  name: Datafold Context
  property_count: 11
  slug: datafold
layout: provider
modified: '2026-06-13'
name: Datafold
nav: Providers
network: true
overview: 'Datafold publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Audit Logs API, Bi Added API, BI API, and 10 more. Tagged areas include Data Reliability, Data Diff, Data Quality, Column-Level Lineage, and Data Pipeline.


  The Datafold catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Datafold''s developer surface includes authentication, documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Datafold Plans Pricing
  plan_count: 3
  slug: datafold-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Datafold Rate Limits
  slug: datafold-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Datafold — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: datafold-jsonschema-spectral-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.1
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 75.2
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 35.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/datafold/datafold-2026-06-20T175639.png
security:
- kind: authentication
  name: Datafold Authentication
  slug: datafold-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Datafold Domain Security
  slug: datafold-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Datafold Trust Center
  slug: datafold-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: datafold
tags:
- Data Reliability
- Data Diff
- Data Quality
- Column-Level Lineage
- Data Pipeline
- CI/CD Integration
- Anomaly Detection
- Data Observability
- Data Migrations
website: https://www.datafold.com
---
