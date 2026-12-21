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
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-20'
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
artifact_total: 14
collections:
- collection_type: open
  name: Princess Beef Heavy Industries pb33f Giftshop API
  slug: open-princess-beef-heavy-industries-giftshop
- collection_type: open
  name: Princess Beef Heavy Industries pb33f Giftshop Product API
  slug: open-princess-beef-heavy-industries-product-api
common:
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
- group: auth
  href: https://artifacts.apis.io/princess-beef-heavy-industries/authentication/princess-beef-heavy-industries-authentication.yml
  title: ''
  type: Authentication
  url: authentication/princess-beef-heavy-industries-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pb33f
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


  The Princess Beef Heavy Industries catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Princess Beef Heavy Industries'' developer surface includes authentication and 6 more developer resources.'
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
score:
  band: thin
  composite: 32.1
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
    base: 33.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.1
  coverage:
    artifact_dirs: 14
    catalog_earned: 50.3
    catalog_earned_first_party: 0.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 81.5
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 32.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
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
slug: princess-beef-heavy-industries
tags:
- Commerce
- Documentation
- Editor
- Governance
- Platform
- Product
- Rules
---
