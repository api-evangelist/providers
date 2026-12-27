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
    agent_skills: documented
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Princess Beef Heavy Industries Agentic Access
  operation_count: 6
  slug: princess-beef-heavy-industries-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- description: At Princess Beef Heavy Industries (or as we call it pb33f), we build beautifully designed heavy-duty and enterprise grade software for code hackers and ...
  name: Princess Beef Heavy Industries
  slug: princess-beef-heavy-industries
- baseURL: https://api.pb33f.io/wiretap/giftshop
  baseurl_source: spec
  conformant_ops: 0
  description: product operations
  name: Princess Beef Heavy Industries Product API
  slug: princess-beef-heavy-industries-product-api
artifact_total: 16
collections:
- collection_type: open
  name: Princess Beef Heavy Industries pb33f Giftshop API
  slug: open-princess-beef-heavy-industries-giftshop
- collection_type: open
  name: Princess Beef Heavy Industries pb33f Giftshop Product API
  slug: open-princess-beef-heavy-industries-product-api
common:
- group: design
  href: https://artifacts.apis.io/princess-beef-heavy-industries/rules/princess-beef-heavy-industries-rules.yml
  title: ''
  type: Spectral
  url: rules/princess-beef-heavy-industries-rules.yml
- group: design
  href: https://artifacts.apis.io/princess-beef-heavy-industries/rules/princess-beef-heavy-industries-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/princess-beef-heavy-industries-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/princess-beef-heavy-industries/vocabulary/princess-beef-heavy-industries-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/princess-beef-heavy-industries-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/princess-beef-heavy-industries/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/princess-beef-heavy-industries/data-model/princess-beef-heavy-industries-data-model.yml
  title: ''
  type: DataModel
  url: data-model/princess-beef-heavy-industries-data-model.yml
- group: design
  href: https://artifacts.apis.io/princess-beef-heavy-industries/errors/princess-beef-heavy-industries-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/princess-beef-heavy-industries-problem-types.yml
- group: design
  href: https://artifacts.apis.io/princess-beef-heavy-industries/conformance/princess-beef-heavy-industries-conformance.yml
  title: ''
  type: Conformance
  url: conformance/princess-beef-heavy-industries-conformance.yml
- group: other
  href: https://artifacts.apis.io/princess-beef-heavy-industries/hosts/princess-beef-heavy-industries-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/princess-beef-heavy-industries-hosts.yml
- group: other
  href: https://artifacts.apis.io/princess-beef-heavy-industries/vendors/princess-beef-heavy-industries-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/princess-beef-heavy-industries-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/princess-beef-heavy-industries/plans/princess-beef-heavy-industries-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/princess-beef-heavy-industries-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/princess-beef-heavy-industries/rate-limits/princess-beef-heavy-industries-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/princess-beef-heavy-industries-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/princess-beef-heavy-industries/finops/princess-beef-heavy-industries-finops.yml
  title: ''
  type: FinOps
  url: finops/princess-beef-heavy-industries-finops.yml
- group: agent
  href: https://artifacts.apis.io/princess-beef-heavy-industries/agentic-access/princess-beef-heavy-industries-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/princess-beef-heavy-industries-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/princess-beef-heavy-industries/security/princess-beef-heavy-industries-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/princess-beef-heavy-industries-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pb33f.io
- group: auth
  href: https://artifacts.apis.io/princess-beef-heavy-industries/authentication/princess-beef-heavy-industries-authentication.yml
  title: ''
  type: Authentication
  url: authentication/princess-beef-heavy-industries-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pb33f
coverage:
  checked: '2026-12-21'
  detail: Documentation page provides API description but no machine-readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://pb33f.io/wiretap/giftshop-api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2025-01-08'
description: At Princess Beef Heavy Industries (or as we call it pb33f), we build beautifully designed heavy-duty and enterprise grade software for code hackers and ...
finops:
- has_sources: false
  method: generated
  name: Princess Beef Heavy Industries Finops
  primary_unit: request
  service_category: API
  slug: princess-beef-heavy-industries-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/princess-beef-heavy-industries.png
json_schemas:
- name: pb33f Giftshop Error
  property_count: 5
  slug: error
- name: pb33f Giftshop Product
  property_count: 7
  slug: product
jsonld:
- class_count: 0
  name: Princess Beef Heavy Industries Context
  property_count: 2
  slug: princess-beef-heavy-industries-context
layout: provider
modified: '2026-05-19'
name: Princess Beef Heavy Industries
nav: Providers
network: true
overview: 'Princess Beef Heavy Industries publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Product API, and 1 more. Tagged areas include Commerce, Documentation, Editor, Governance, and Platform.


  The Princess Beef Heavy Industries catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Princess Beef Heavy Industries'' developer surface includes authentication and 16 more developer resources.'
plans:
- name: Princess Beef Heavy Industries Plans Pricing
  plan_count: 3
  slug: princess-beef-heavy-industries-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Princess Beef Heavy Industries Rate Limits
  slug: princess-beef-heavy-industries-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Princess Beef Heavy Industries — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: princess-beef-heavy-industries-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Princess Beef Heavy Industries API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: princess-beef-heavy-industries-rules
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.93
  coverage:
    artifact_dirs: 26
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.8
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 81.5
    developer_ergonomics: 22.7
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 32.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/princess-beef-heavy-industries/princess-beef-heavy-industries-2026-06-20T192117.png
security:
- kind: authentication
  name: Princess Beef Heavy Industries Authentication
  slug: princess-beef-heavy-industries-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Princess Beef Heavy Industries Domain Security
  slug: princess-beef-heavy-industries-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: princess-beef-heavy-industries-create-and-fetch-product
  slug: princess-beef-heavy-industries-create-and-fetch-product
  url: https://artifacts.apis.io/princess-beef-heavy-industries/skills/princess-beef-heavy-industries-create-and-fetch-product.md
slug: princess-beef-heavy-industries
tags:
- Commerce
- Documentation
- Editor
- Governance
- Platform
- Product
- Rules
website: https://pb33f.io
---
