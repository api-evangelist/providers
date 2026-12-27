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
  band: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Genderize.io Agentic Access
  operation_count: 1
  slug: genderize-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://api.genderize.io
  baseurl_source: declared
  description: Predict the gender of one or more first names.
  name: Genderize.io Gender Prediction API
  slug: genderize-gender-prediction-api
artifact_total: 17
collections:
- collection_type: open
  name: Genderize.io Gender Prediction API
  slug: open-genderize-gender-prediction-api
common:
- group: agent
  href: https://artifacts.apis.io/genderize/agentic-access/genderize-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/genderize-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/genderize/security/genderize-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genderize-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genderize.io
- group: docs
  title: ''
  type: Documentation
  url: https://genderize.io/documentation
- group: commercial
  title: ''
  type: Pricing
  url: https://genderize.io/pricing
- group: commercial
  href: https://artifacts.apis.io/genderize/plans/genderize-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/genderize-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/genderize/rate-limits/genderize-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/genderize-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/genderize/finops/genderize-finops.yml
  title: ''
  type: FinOps
  url: finops/genderize-finops.yml
- group: start
  title: ''
  type: Login
  url: https://genderize.io/login
- group: operate
  title: ''
  type: FAQ
  url: https://genderize.io/faq
- group: company
  title: ''
  type: Blog
  url: https://genderize.io/blog
- group: other
  title: ''
  type: X
  url: https://x.com/genderizeio
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/genderize
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/demografix
- group: operate
  title: ''
  type: StatusPage
  url: https://status.genderize.io
created: '2026-06-13'
description: Free REST API that predicts the gender of a first name with probability scores based on name statistics from millions of users worldwide. Part of the Demografix suite alongside Agify (age prediction) and Nationalize (nationality prediction), sharing a single API key across all three services.
examples:
- key_count: 3
  name: Authenticated Request
  slug: authenticated-request
- key_count: 3
  name: Batch Names Request
  slug: batch-names-request
- key_count: 3
  name: Country Scoped Request
  slug: country-scoped-request
- key_count: 3
  name: Single Name Request
  slug: single-name-request
- key_count: 3
  name: Unknown Gender Response
  slug: unknown-gender-response
finops:
- has_sources: false
  method: generated
  name: Genderize.io Finops
  primary_unit: ''
  service_category: ''
  slug: genderize-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/genderize.png
json_schemas:
- name: ErrorResponse
  property_count: 1
  slug: error-response
- name: GenderPrediction
  property_count: 4
  slug: gender-prediction
jsonld:
- class_count: 2
  name: context Context
  property_count: 6
  slug: context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.genderize.io over HTTP; 1 tool listed.
  name: Genderize.io MCP Server
  slug: genderize
modified: '2026-06-13'
name: Genderize.io
nav: Providers
network: true
overview: 'Genderize.io publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Gender Prediction API. Tagged areas include Gender, Name, Predictions, Demographics, and Machine Learning.


  The Genderize.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Genderize.io''s developer surface includes documentation, pricing, FAQ, engineering blog, and 11 more developer resources.'
plans:
- name: Genderize.io Plans Pricing
  plan_count: 3
  slug: genderize-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 4
  name: Genderize.io Rate Limits
  slug: genderize-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Genderize.io — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: genderize-jsonschema-spectral-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    base: 32.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.9
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.3
    catalog_earned_first_party: 0.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 9.8
    contract_quality: 56.4
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 30.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/genderize/genderize-2026-06-20T181721.png
security:
- kind: domain-security
  name: Genderize.io Domain Security
  slug: genderize-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
slug: genderize
tags:
- Gender
- Name
- Predictions
- Demographics
- Machine Learning
- Statistics
website: https://genderize.io
---
