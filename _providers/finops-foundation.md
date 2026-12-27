---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: FinOps Foundation Agentic Access
  operation_count: 5
  slug: finops-foundation-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.example.com/focus/v1
  baseurl_source: spec
  description: Endpoints for querying contract commitment data, a supplemental dataset introduced in FOCUS v1.3 that isolates contract terms from cost and usage rows.
  name: FinOps Foundation Contract Commitments API
  slug: finops-foundation-contract-commitments-api
- baseURL: https://api.example.com/focus/v1
  baseurl_source: spec
  description: Endpoints for querying FOCUS-compliant cost and usage data, the primary dataset defined by the FOCUS specification.
  name: FinOps Foundation Cost and Usage API
  slug: finops-foundation-cost-and-usage-api
- baseURL: https://api.example.com/focus/v1
  baseurl_source: spec
  description: Endpoints for retrieving metadata about the FOCUS dataset schema, including column definitions, data types, and version information.
  name: FinOps Foundation Schema Metadata API
  slug: finops-foundation-schema-metadata-api
artifact_total: 17
collections:
- collection_type: open
  name: FinOps Foundation FOCUS Cost and Usage Contract Commitments API
  slug: open-finops-foundation-contract-commitments-api
- collection_type: open
  name: FinOps Foundation FOCUS Contract Commitments Cost and Usage API
  slug: open-finops-foundation-cost-and-usage-api
- collection_type: open
  name: FinOps Foundation FOCUS Cost and Usage API
  slug: open-finops-foundation-focus-cost-and-usage
- collection_type: open
  name: FinOps Foundation FOCUS Cost and Usage Contract Commitments Schema Metadata API
  slug: open-finops-foundation-schema-metadata-api
common:
- group: commercial
  href: https://artifacts.apis.io/finops-foundation/plans/finops-foundation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finops-foundation-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/finops-foundation/rate-limits/finops-foundation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/finops-foundation-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/finops-foundation/finops/finops-foundation-finops.yml
  title: ''
  type: FinOps
  url: finops/finops-foundation-finops.yml
- group: other
  href: https://artifacts.apis.io/finops-foundation/capabilities/finops-foundation-capability-edges.yml
  title: FinOps Foundation Business Capability Map
  type: CapabilityMap
  url: capabilities/finops-foundation-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/FinOps-Open-Cost-and-Usage-Spec/FOCUS_Spec/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/FinOps-Open-Cost-and-Usage-Spec/FOCUS_Spec/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/FinOps-Open-Cost-and-Usage-Spec/FOCUS_Spec/blob/working_draft/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/finops-foundation/agentic-access/finops-foundation-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/finops-foundation-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/finops-foundation/security/finops-foundation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finops-foundation-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/finops-foundation/authentication/finops-foundation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finops-foundation-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/finops-foundation
- group: company
  title: ''
  type: Website
  url: https://www.finops.org/
- group: operate
  title: ''
  type: Community
  url: https://www.finops.org/community/
- group: company
  title: ''
  type: Blog
  url: https://www.finops.org/feed/
created: '2026-01-02'
description: The FinOps Foundation aims to help organizations optimize their cloud spending and improve cloud financial management practices. By providing education, tools, and resources, the foundation equips teams with the skills and knowledge needed to effectively manage cloud costs.
finops:
- has_sources: false
  method: generated
  name: FinOps Foundation Finops
  primary_unit: request
  service_category: API
  slug: finops-foundation-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/finops-foundation.png
json_schemas:
- name: FOCUS Contract Commitment Record
  property_count: 13
  slug: finops-foundation-contract-commitment-record
- name: FOCUS Cost and Usage Record
  property_count: 48
  slug: finops-foundation-cost-and-usage-record
jsonld:
- class_count: 0
  name: Finops Foundation Context
  property_count: 54
  slug: finops-foundation-context
layout: provider
modified: '2026-05-19'
name: FinOps Foundation
nav: Providers
network: true
overview: 'FinOps Foundation publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Contract Commitments API, Cost and Usage API, and Schema Metadata API. Tagged areas include Budgets, Costs, and FinOps.


  The FinOps Foundation catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FinOps Foundation''s developer surface includes authentication, engineering blog, and 12 more developer resources.'
plans:
- name: FinOps Foundation Plans Pricing
  plan_count: 3
  slug: finops-foundation-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: FinOps Foundation Rate Limits
  slug: finops-foundation-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: FinOps Foundation — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: finops-foundation-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 34.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.46
  coverage:
    artifact_dirs: 17
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 68.8
    developer_ergonomics: 34.9
    discoverability: 48.2
    operational_transparency: 26.2
  previous_composite: 34.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/finops-foundation/finops-foundation-2026-06-20T181221.png
security:
- kind: authentication
  name: FinOps Foundation Authentication
  slug: finops-foundation-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: FinOps Foundation Domain Security
  slug: finops-foundation-domain-security
  summary_line: TLSv1.3 · DMARC
slug: finops-foundation
tags:
- Budgets
- Costs
- FinOps
website: https://www.finops.org/
---
