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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Seneca is a microservices toolkit for Node.js that uses a pattern-matching approach to message handling. It provides transport independence, allowing services to communicate over HTTP, TCP, or message
  name: Seneca
  slug: seneca
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/seneca/plans/seneca-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seneca-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/seneca/rate-limits/seneca-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/seneca-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/seneca/finops/seneca-finops.yml
  title: ''
  type: FinOps
  url: finops/seneca-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/senecajs/seneca/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/senecajs/seneca/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/senecajs/seneca/blob/master/CODE_OF_CONDUCT.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/senecajs/seneca/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/seneca/security/seneca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seneca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://senecajs.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://senecajs.org/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/senecajs
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/senecajs/seneca
- group: build
  title: ''
  type: Plugins
  url: https://senecajs.org/plugins/
created: '2026-03-26'
description: Seneca is a microservices toolkit for Node.js that uses a pattern-matching approach to message handling. It provides transport independence, allowing services to communicate over HTTP, TCP, or message queues without changing business logic. Seneca emphasizes simplicity and composability through its plugin-based architecture.
finops:
- has_sources: false
  method: generated
  name: Seneca Finops
  primary_unit: request
  service_category: API
  slug: seneca-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/seneca.png
json_schemas:
- name: Seneca Configuration
  property_count: 8
  slug: seneca-configuration
layout: provider
modified: '2026-03-26'
name: Seneca
nav: Providers
network: true
overview: 'Seneca is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Framework, JavaScript, Message Handling, Microservices, and Node.js.


  The Seneca catalog on APIs.io includes 1 Spectral governance ruleset.


  Seneca''s developer surface includes getting-started guide and 12 more developer resources.'
plans:
- name: Seneca Plans Pricing
  plan_count: 3
  slug: seneca-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Seneca Rate Limits
  slug: seneca-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Seneca — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: seneca-jsonschema-spectral-rules
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    - against: base
      contribution: 2.4
      facet: open_source
      score: 40.0
      weight: 0.1
    base: 16.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.34
  coverage:
    artifact_dirs: 9
    catalog_earned: 46.7
    catalog_earned_first_party: 0.0
    catalog_gap: 68.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 8.6
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 40.0
  previous_composite: 16.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/seneca/seneca-2026-06-20T193656.png
security:
- kind: domain-security
  name: Seneca Domain Security
  slug: seneca-domain-security
  summary_line: TLSv1.3
slug: seneca
tags:
- Framework
- JavaScript
- Message Handling
- Microservices
- Node.js
- Pattern Matching
- Plugins
website: https://senecajs.org/
---
