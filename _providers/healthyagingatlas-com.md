---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    operation_distinctiveness: na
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
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API access to supplement data and MCP services as described in the developer portal.
  name: Healthy Aging Atlas API
  slug: healthy-aging-atlas-api
- description: 'Healthy Aging Atlas API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Healthy Aging Atlas API
  slug: healthyagingatlas-com-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/healthyagingatlas-com/rules/healthyagingatlas-com-rules.yml
  title: ''
  type: Spectral
  url: rules/healthyagingatlas-com-rules.yml
- group: design
  href: https://artifacts.apis.io/healthyagingatlas-com/json-ld/healthyagingatlas-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/healthyagingatlas-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/healthyagingatlas-com/vocabulary/healthyagingatlas-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/healthyagingatlas-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/healthyagingatlas-com/data-model/healthyagingatlas-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/healthyagingatlas-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/healthyagingatlas-com/conformance/healthyagingatlas-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/healthyagingatlas-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/healthyagingatlas-com/llms/healthyagingatlas-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/healthyagingatlas-com-llms.txt
- group: other
  href: https://artifacts.apis.io/healthyagingatlas-com/hosts/healthyagingatlas-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/healthyagingatlas-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/healthyagingatlas-com/vendors/healthyagingatlas-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/healthyagingatlas-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://healthyagingatlas.com/trust/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://healthyagingatlas.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://healthyagingatlas.com/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://healthyagingatlas.com/guides/evaluating-supplement-information/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://healthyagingatlas.com/developers/
- group: auth
  href: https://artifacts.apis.io/healthyagingatlas-com/security/healthyagingatlas-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healthyagingatlas-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://healthyagingatlas.com/
coverage:
  checked: '2026-11-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite developer portal presence.
  evidence:
  - status: 200
    url: https://healthyagingatlas.com/developers/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Healthy Aging Atlas provides a curated evidence library of dietary supplements, ranking them based on human clinical trial data and expert medical review. The platform aims to help users make informed health decisions without hype, offering transparent sourcing, detailed study references, and regularly updated rankings for a wide range of health goals.
image: https://healthyagingatlas.com/haa-logo-mark.png
json_schemas:
- name: PostApiMcpRequest
  property_count: 4
  slug: healthyagingatlas-com-post-api-mcp-request
jsonld:
- class_count: 1
  name: Healthyagingatlas Com Context
  property_count: 4
  slug: healthyagingatlas-com-context
layout: provider
modified: '2026-11-11'
name: Healthy Aging Atlas
nav: Providers
network: true
overview: 'Healthy Aging Atlas is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Supplements, Evidence, Longevity, and Nutrition.


  The Healthy Aging Atlas catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Healthy Aging Atlas'' developer surface includes documentation and 14 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Healthy Aging Atlas API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: healthyagingatlas-com-rules
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    base: 22.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.67
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/healthyagingatlas-com/healthyagingatlas-com-2026-12-08T214103.png
security:
- kind: domain-security
  name: Healthy Aging Atlas Domain Security
  slug: healthyagingatlas-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: healthyagingatlas-com
tags:
- Health
- Supplements
- Evidence
- Longevity
- Nutrition
- Company
website: https://healthyagingatlas.com/
---
