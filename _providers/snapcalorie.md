---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://us-central1-snapcalorieb2bapi.cloudfunctions.net
  baseurl_source: declared
  description: The SnapCalorie API analyzes food from a free-text description and/or an image or image URL and returns the identified foods, portions and nutrition, and also offers single-food nutrition lookup, nutr
  name: SnapCalorie API
  slug: snapcalorie-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/snapcalorie/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/snapcalorie/rate-limits/snapcalorie-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/snapcalorie-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/snapcalorie/plans/snapcalorie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snapcalorie-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/snapcalorie/rules/snapcalorie-rules.yml
  title: ''
  type: Spectral
  url: rules/snapcalorie-rules.yml
- group: design
  href: https://artifacts.apis.io/snapcalorie/json-ld/snapcalorie-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/snapcalorie-context.jsonld
- group: design
  href: https://artifacts.apis.io/snapcalorie/vocabulary/snapcalorie-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/snapcalorie-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/snapcalorie/data-model/snapcalorie-data-model.yml
  title: ''
  type: DataModel
  url: data-model/snapcalorie-data-model.yml
- group: design
  href: https://artifacts.apis.io/snapcalorie/conventions/snapcalorie-conventions.yml
  title: ''
  type: Conventions
  url: conventions/snapcalorie-conventions.yml
- group: auth
  href: https://artifacts.apis.io/snapcalorie/authentication/snapcalorie-authentication.yml
  title: ''
  type: Authentication
  url: authentication/snapcalorie-authentication.yml
- group: design
  href: https://artifacts.apis.io/snapcalorie/errors/snapcalorie-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/snapcalorie-problem-types.yml
- group: design
  href: https://artifacts.apis.io/snapcalorie/conformance/snapcalorie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/snapcalorie-conformance.yml
- group: other
  href: https://artifacts.apis.io/snapcalorie/overlays/snapcalorie-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/snapcalorie-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/snapcalorie/hosts/snapcalorie-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/snapcalorie-hosts.yml
- group: build
  href: https://artifacts.apis.io/snapcalorie/integrations/snapcalorie-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/snapcalorie-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/snapcalorie/vendors/snapcalorie-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/snapcalorie-vendors.yml
- group: auth
  href: https://artifacts.apis.io/snapcalorie/security/snapcalorie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snapcalorie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.snapcalorie.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://snapcalorie.github.io/
- group: docs
  title: ''
  type: Documentation
  url: https://snapcalorie.github.io/docs/analysis
- group: docs
  title: ''
  type: APIReference
  url: https://snapcalorie.github.io/docs/analysis
- group: start
  title: ''
  type: GettingStarted
  url: https://snapcalorie.github.io/docs/pricing
- group: commercial
  title: ''
  type: Pricing
  url: https://snapcalorie.github.io/docs/pricing
- group: start
  title: ''
  type: SignUp
  url: https://buy.stripe.com/eVa02xepj4Tyfh65kF
- group: start
  title: ''
  type: Login
  url: https://app.snapcalorie.com/
- group: company
  title: ''
  type: Blog
  url: https://www.snapcalorie.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SnapCalorie
- group: operate
  title: ''
  type: Support
  url: mailto:api_support@snapcalorie.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.snapcalorie.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.snapcalorie.com/privacy.html
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.snapcalorie.com/faq.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.snapcalorie.com/privacy.html
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://buy.stripe.com/mcp
  - status: 200
    url: https://www.snapcalorie.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: SnapCalorie (Perception Labs, Inc. DBA SnapCalorie) builds an AI calorie and nutrition tracking app that estimates the foods, portions and nutrition in a meal from a photo, voice note or text description, grounded in its team's Nutrition5k research. It also sells the same models as the SnapCalorie API, a key-authenticated REST API for food image and description analysis, single-food nutrition lookup, nutrition label parsing, UPC barcode lookup and API key usage reporting.
image: https://snapcalorie.github.io/img/snapcalorie.png
json_schemas:
- name: GetUsageResponse
  property_count: 2
  slug: snapcalorie-get-usage-response
jsonld:
- class_count: 1
  name: Snapcalorie Context
  property_count: 2
  slug: snapcalorie-context
layout: provider
modified: '2026-12-23'
name: SnapCalorie
nav: Providers
network: true
overview: 'SnapCalorie is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Nutrition, Food, Health, and Computer Vision.


  The SnapCalorie catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SnapCalorie''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, engineering blog, and 24 more developer resources.'
plans:
- name: SnapCalorie Plans Pricing
  plan_count: 2
  slug: snapcalorie-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: SnapCalorie Rate Limits
  slug: snapcalorie-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: SnapCalorie API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: snapcalorie-rules
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 12.1
      score: 17.9
      weight: 0.15
    base: 39.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.67
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.2
    catalog_earned_first_party: 16.0
    catalog_gap: 45.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 57.6
    discoverability: 66.1
    operational_transparency: 23.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SnapCalorie Authentication
  slug: snapcalorie-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SnapCalorie Domain Security
  slug: snapcalorie-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: analyze-meal
  slug: snapcalorie-analyze-meal
  url: https://artifacts.apis.io/snapcalorie/skills/snapcalorie-analyze-meal.md
- name: lookup-packaged-food
  slug: snapcalorie-lookup-packaged-food
  url: https://artifacts.apis.io/snapcalorie/skills/snapcalorie-lookup-packaged-food.md
slug: snapcalorie
tags:
- Company
- Nutrition
- Food
- Health
- Computer Vision
- Artificial Intelligence
- Calorie Tracking
website: https://www.snapcalorie.com/
---
