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
  band: agent-aware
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.interakt.co
  baseurl_source: declared
  description: 'Resulticks API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-10-25); not the provider''s own document.'
  name: Resulticks API
  slug: interakt-co-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/interakt-co/plans/interakt-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/interakt-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/interakt-co/rules/interakt-co-rules.yml
  title: ''
  type: Spectral
  url: rules/interakt-co-rules.yml
- group: design
  href: https://artifacts.apis.io/interakt-co/json-ld/interakt-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/interakt-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/interakt-co/vocabulary/interakt-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/interakt-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/interakt-co/data-model/interakt-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/interakt-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/interakt-co/conformance/interakt-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/interakt-co-conformance.yml
- group: other
  href: https://artifacts.apis.io/interakt-co/hosts/interakt-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/interakt-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/interakt-co/vendors/interakt-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/interakt-co-vendors.yml
- group: auth
  href: https://artifacts.apis.io/interakt-co/security/interakt-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/interakt-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://interakt.co
- group: docs
  title: ''
  type: Documentation
  url: https://interakt.co/docs_subdomain/index/
- group: docs
  title: ''
  type: APIReference
  url: https://interakt.co/docs_subdomain/api/
- group: operate
  title: ''
  type: Support
  url: https://interakt.co/docs_subdomain/index/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://interakt.co
coverage:
  checked: '2026-10-25'
  detail: The API reference page provides only HTML documentation without any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://interakt.co/docs_subdomain/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-25'
description: Resulticks provides a cloud-based marketing automation platform that enables businesses to orchestrate personalized, real‑time customer journeys across channels such as email, SMS, push notifications, and social media. Leveraging AI‑driven insights, the platform helps marketers segment audiences, trigger actions based on behavior, and measure campaign performance with robust analytics. Founded in 2012 and backed by 500‑global, Resulticks serves enterprises worldwide, offering APIs for campaign management, contact handling, and analytics integration, empowering developers to embed advanced engagement capabilities directly into their applications.
json_schemas:
- name: PostApiV1LeadsRequest
  property_count: 6
  slug: interakt-co-post-api-v1-leads-request
- name: PostApiV1MembersRequest
  property_count: 6
  slug: interakt-co-post-api-v1-members-request
jsonld:
- class_count: 2
  name: Interakt Co Context
  property_count: 9
  slug: interakt-co-context
layout: provider
modified: '2026-10-25'
name: Resulticks
nav: Providers
network: true
overview: 'Resulticks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Automation, Cloud, and Artificial Intelligence.


  The Resulticks catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Resulticks'' developer surface includes documentation, API reference, support, and 11 more developer resources.'
plans:
- name: Resulticks Plans Pricing
  plan_count: 17
  slug: interakt-co-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Resulticks API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: interakt-co-rules
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    base: 25.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.21
  coverage:
    artifact_dirs: 17
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 22.6
    developer_ergonomics: 30.2
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 24.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/interakt-co/interakt-co-2026-11-03T133930.png
security:
- kind: domain-security
  name: Resulticks Domain Security
  slug: interakt-co-domain-security
  summary_line: TLSv1.3 · HSTS
slug: interakt-co
tags:
- Company
- Marketing
- Automation
- Cloud
- Artificial Intelligence
website: https://interakt.co
---
