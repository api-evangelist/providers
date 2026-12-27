---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
    operation_distinctiveness: na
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
  score: 20.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Dell Technologies Agentic Access
  operation_count: 1
  slug: dell-technologies-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://developer.dell.com/apis
  baseurl_source: declared
  description: Enterprise IT operations
  name: Dell Technologies Enterprise IT API
  slug: dell-technologies-enterprise-it-api
artifact_total: 14
collections:
- collection_type: open
  name: Dell Technologies API
  slug: open-dell-technologies-dell-api
- collection_type: open
  name: Dell Technologies Enterprise IT API
  slug: open-dell-technologies-enterprise-it-api
common:
- group: commercial
  href: https://artifacts.apis.io/dell-technologies/plans/dell-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dell-technologies-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dell-technologies/rate-limits/dell-technologies-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dell-technologies-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dell-technologies/finops/dell-technologies-finops.yml
  title: ''
  type: FinOps
  url: finops/dell-technologies-finops.yml
- group: agent
  href: https://artifacts.apis.io/dell-technologies/agentic-access/dell-technologies-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dell-technologies-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dell-technologies/security/dell-technologies-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dell-technologies-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dell-technologies/security/dell-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dell-technologies-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dell-technologies/authentication/dell-technologies-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dell-technologies-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/delltechnologies
- group: company
  title: ''
  type: Website
  url: https://www.dell.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.dell.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/dell
- group: operate
  title: ''
  type: Support
  url: https://www.dell.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.dell.com/en-us/blog/
- group: design
  href: https://artifacts.apis.io/dell-technologies/json-ld/dell-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dell-context.jsonld
- group: design
  href: https://artifacts.apis.io/dell-technologies/vocabulary/dell-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dell-vocabulary.yml
created: '2024-12-03'
description: Dell Technologies is a global Fortune 500 technology company that designs, develops, manufactures, and supports a wide range of computing products, including PCs, servers, storage, networking equipment, and software services. Dell publishes a developer platform exposing APIs and SDKs for managing PowerEdge servers, PowerStore storage, PowerScale, OpenManage, APEX, and related infrastructure products, enabling automation of IT operations and integration into enterprise tooling.
finops:
- has_sources: true
  method: generated
  name: Dell Technologies Finops
  primary_unit: varies
  service_category: Enterprise IT / Infrastructure
  slug: dell-technologies-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dell-technologies.png
json_schemas:
- name: Dell Server
  property_count: 5
  slug: dell-server
jsonld:
- class_count: 3
  name: Dell Context
  property_count: 6
  slug: dell-context
layout: provider
modified: '2026-05-19'
name: Dell Technologies
nav: Providers
network: true
overview: 'Dell Technologies publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Enterprise IT API. Tagged areas include Enterprise IT, Infrastructure, Servers, Storage, and Cloud.


  The Dell Technologies catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Dell Technologies'' developer surface includes authentication, GitHub presence, support, engineering blog, and 11 more developer resources.'
plans:
- name: Dell Technologies Plans Pricing
  plan_count: 1
  slug: dell-technologies-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: Dell Technologies Rate Limits
  slug: dell-technologies-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Dell Technologies — dell api rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 3
  slug: dell-technologies-dell-api-rules
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Dell Technologies — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: dell-technologies-jsonschema-spectral-rules
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    base: 37.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.24
  coverage:
    artifact_dirs: 17
    catalog_earned: 63.4
    catalog_earned_first_party: 0.0
    catalog_gap: 51.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 27.3
    contract_quality: 65.7
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 39.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/dell-technologies/dell-technologies-2026-06-20T175900.png
security:
- kind: authentication
  name: Dell Technologies Authentication
  slug: dell-technologies-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Dell Technologies Domain Security
  slug: dell-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dell Technologies Vulnerability Disclosure
  slug: dell-technologies-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: dell-technologies
tags:
- Enterprise IT
- Infrastructure
- Servers
- Storage
- Cloud
- Automation
website: https://www.dell.com/
---
