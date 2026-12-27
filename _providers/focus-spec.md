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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: FOCUS defines a common normalized data schema for cloud and technology billing data. The specification is delivered as a set of normative documents and supporting artifacts (column library, requiremen
  name: FOCUS (FinOps Open Cost and Usage Specification)
  slug: focus-spec
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/focus-spec/rules/focus-spec-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/focus-spec-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/focus-spec/llms/focus-spec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/focus-spec-llms.txt
- group: agent
  href: https://artifacts.apis.io/focus-spec/well-known/focus-spec-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/focus-spec-well-known.yml
- group: other
  href: https://artifacts.apis.io/focus-spec/hosts/focus-spec-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/focus-spec-hosts.yml
- group: other
  href: https://artifacts.apis.io/focus-spec/vendors/focus-spec-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/focus-spec-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://focus.finops.org/sandbox/
- group: commercial
  title: ''
  type: Pricing
  url: https://focus.finops.org/docs/specification/v1-5/columns/sku-price/pricing-unit/
- group: start
  title: ''
  type: Login
  url: https://community.finops.org/login
- group: start
  title: ''
  type: GettingStarted
  url: https://focus.finops.org/docs/implementation/get-started/get-started-with-focus-datasets/
- group: docs
  title: ''
  type: Documentation
  url: https://focus.finops.org/docs/use-cases/
- group: commercial
  href: https://artifacts.apis.io/focus-spec/plans/focus-spec-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/focus-spec-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/focus-spec/rate-limits/focus-spec-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/focus-spec-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/focus-spec/finops/focus-spec-finops.yml
  title: ''
  type: FinOps
  url: finops/focus-spec-finops.yml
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
- group: auth
  href: https://artifacts.apis.io/focus-spec/security/focus-spec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/focus-spec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://focus.finops.org/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/FinOps-Open-Cost-and-Usage-Spec/FOCUS_Spec
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FinOps-Open-Cost-and-Usage-Spec
- group: docs
  href: https://artifacts.apis.io/focus-spec/json-schema/focus-billing-record-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/focus-billing-record-schema.json
- group: operate
  title: ''
  type: Support
  url: https://focus.finops.org/support
coverage:
  checked: '2026-12-22'
  detail: Documentation is public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found after exhaustive probing.
  evidence:
  - status: 0
    url: https://api.finops.org/openapi.json
  - status: 0
    url: https://api.finops.org/v1/openapi.json
  - status: 200
    url: https://focus.finops.org/docs/specification/v1-5/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-27'
description: FOCUS, the FinOps Open Cost and Usage Specification, is an open standard maintained under the FinOps Foundation that normalizes cost and usage data across cloud, SaaS, data center, and other technology vendors. FOCUS defines a common data schema, a controlled vocabulary of column names, allowed values, and pricing attributes so that practitioners can apply a consistent set of FinOps practices regardless of which provider generated the underlying billing dataset. FOCUS is purely a data specification rather than a REST API; conforming providers expose exports of their billing data in the FOCUS format, and tooling consumes those exports against the published column library, data model, and validator.
finops:
- has_sources: false
  method: generated
  name: FOCUS (FinOps Open Cost and Usage Specification) Finops
  primary_unit: request
  service_category: API
  slug: focus-spec-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/focus-spec.png
json_schemas:
- name: FOCUS Billing Record
  property_count: 47
  slug: focus-billing-record
layout: provider
modified: '2026-04-28'
name: FOCUS (FinOps Open Cost and Usage Specification)
nav: Providers
network: true
overview: 'FOCUS (FinOps Open Cost and Usage Specification) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Billing, Cost and Usage, FinOps, Open Standard, and Specification.


  The FOCUS (FinOps Open Cost and Usage Specification) catalog on APIs.io includes 1 Spectral governance ruleset.


  FOCUS (FinOps Open Cost and Usage Specification)''s developer surface includes sandbox, pricing, getting-started guide, documentation, support, and 17 more developer resources.'
plans:
- name: FOCUS (FinOps Open Cost and Usage Specification) Plans Pricing
  plan_count: 3
  slug: focus-spec-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: FOCUS (FinOps Open Cost and Usage Specification) Rate Limits
  slug: focus-spec-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: FOCUS (FinOps Open Cost and Usage Specification) — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: focus-spec-jsonschema-spectral-rules
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 22.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.35
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.7
    catalog_earned_first_party: 0.0
    catalog_gap: 68.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.7
  facets:
    access_clarity: 25.5
    contract_governance: 9.8
    contract_quality: 8.6
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 26.2
  previous_composite: 13.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/focus-spec/focus-spec-2026-06-20T181352.png
security:
- kind: domain-security
  name: FOCUS (FinOps Open Cost and Usage Specification) Domain Security
  slug: focus-spec-domain-security
  summary_line: TLSv1.3 · DMARC
slug: focus-spec
tags:
- Billing
- Cost and Usage
- FinOps
- Open Standard
- Specification
website: https://focus.finops.org/
---
