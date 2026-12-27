---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: NutrientsDB Agentic Access
  operation_count: 1
  slug: nutrientsdb-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://www.nutrientsdb.com/api
  baseurl_source: declared
  description: The Foods API from NutrientsDB — 1 operation(s) for foods.
  name: NutrientsDB Foods API
  slug: nutrientsdb-foods-api
arazzos:
- description: 'Two-step flow over the free, keyless NutrientsDB Sample API: search the public 1,000-food sample by name fragment, then re-fetch the chosen record by its stable public_id. Both steps use the single pu'
  name: Resolve a food name to a NutrientsDB record and read its nutrient profile
  slug: nutrientsdb-search-then-lookup
artifact_total: 15
collections:
- collection_type: open
  name: NutrientsDB Sample Foods API
  slug: open-nutrientsdb-foods-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.nutrientsdb.com/
- group: agent
  href: https://artifacts.apis.io/nutrientsdb/mcp/nutrientsdb-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nutrientsdb-mcp.yml
- group: other
  href: https://artifacts.apis.io/nutrientsdb/overlays/nutrientsdb-sample-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nutrientsdb-sample-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nutrientsdb/agentic-access/nutrientsdb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nutrientsdb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nutrientsdb/security/nutrientsdb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nutrientsdb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nutrientsdb/authentication/nutrientsdb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nutrientsdb-authentication.yml
- group: design
  href: https://artifacts.apis.io/nutrientsdb/conventions/nutrientsdb-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nutrientsdb-conventions.yml
- group: design
  href: https://artifacts.apis.io/nutrientsdb/lifecycle/nutrientsdb-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nutrientsdb-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nutrientsdb/conformance/nutrientsdb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nutrientsdb-conformance.yml
- group: design
  href: https://artifacts.apis.io/nutrientsdb/vocabulary/nutrientsdb-nutrient-schema.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nutrientsdb-nutrient-schema.yml
- group: agent
  href: https://artifacts.apis.io/nutrientsdb/llms/nutrientsdb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nutrientsdb-llms.txt
- group: agent
  href: https://artifacts.apis.io/nutrientsdb/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.nutrientsdb.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.nutrientsdb.com/api/docs
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/57076285/2sBY4TqJ5d
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/colinearstudio
- group: company
  title: ''
  type: Blog
  url: https://www.nutrientsdb.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.nutrientsdb.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nutrientsdb.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nutrientsdb.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nutrientsdb.com/privacy
- group: commercial
  href: https://artifacts.apis.io/nutrientsdb/terms/nutrientsdb-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nutrientsdb-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nutrientsdb/privacy/nutrientsdb-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nutrientsdb-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/nutrientsdb/ai-preferences/nutrientsdb-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nutrientsdb-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nutrientsdb/data-license/nutrientsdb-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nutrientsdb-data-license.yml
created: '2026-08-02'
description: A curated global food-composition dataset of roughly 2.9 million food entries across 86 normalized nutrient fields, deduplicated across 180+ countries and sold under a one-time license as a downloadable file for local use rather than as a hosted, metered API. Every nutrient value is expressed per 100 g of food, with the unit encoded as a suffix on the field name, and a null value means the source did not report that nutrient rather than that the value is zero. NutrientsDB fronts the licensed dataset with a free, keyless, read-only Sample API that exposes a public 1,000-food slice carrying the identical 86-field schema, so developers, researchers, and AI builders can inspect the shape and density of the data before licensing it. The same sample is mirrored as plain JSON on GitHub and Hugging Face.
examples:
- key_count: 2
  name: NutrientsDB Error Missing Params
  slug: nutrientsdb-error-missing-params
- key_count: 2
  name: NutrientsDB Error Not Found
  slug: nutrientsdb-error-not-found
- key_count: 2
  name: NutrientsDB Error Short Q
  slug: nutrientsdb-error-short-q
- key_count: 2
  name: NutrientsDB Lookup
  slug: nutrientsdb-lookup
- key_count: 6
  name: NutrientsDB Search
  slug: nutrientsdb-search
image: https://nutrientsdb.com/og-image.png
json_schemas:
- name: NutrientsDB Food
  property_count: 3
  slug: nutrientsdb-food
layout: provider
modified: '2026-08-09'
name: NutrientsDB
nav: Providers
network: true
overview: 'NutrientsDB publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Foods API. Tagged areas include Nutrition, Food, Nutrients, Food Composition, and Data.


  The NutrientsDB catalog on APIs.io includes 1 Spectral governance ruleset.


  NutrientsDB''s developer surface includes authentication, documentation, API reference, engineering blog, support, pricing, and 19 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: NutrientsDB API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: nutrientsdb-rules
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.14
      facet: regulatory
      mean: 13.3
      score: 12.4
      weight: 0.15
    base: 37.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.83
  coverage:
    artifact_dirs: 31
    catalog_earned: 48.9
    catalog_earned_first_party: 5.0
    catalog_gap: 66.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 33.3
    contract_quality: 71.4
    developer_ergonomics: 34.3
    discoverability: 60.7
    operational_transparency: 4.8
  previous_composite: 37.8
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
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/nutrientsdb/nutrientsdb-2026-09-02T150826.png
security:
- kind: authentication
  name: NutrientsDB Authentication
  slug: nutrientsdb-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: NutrientsDB Domain Security
  slug: nutrientsdb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Evaluate whether the NutrientsDB dataset fits a project
  slug: nutrientsdb-evaluate-dataset-fit
  url: https://artifacts.apis.io/nutrientsdb/skills/nutrientsdb-evaluate-dataset-fit.md
- name: Look up a food's nutrition facts in NutrientsDB
  slug: nutrientsdb-look-up-nutrition
  url: https://artifacts.apis.io/nutrientsdb/skills/nutrientsdb-look-up-nutrition.md
slug: nutrientsdb
tags:
- Nutrition
- Food
- Nutrients
- Food Composition
- Data
- Search
- Sample Data
- Datasets
- AI Builders
- Reference Data
- Open Data
- Keyless API
website: https://www.nutrientsdb.com/
---
