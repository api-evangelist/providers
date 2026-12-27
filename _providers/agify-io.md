---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Agify.io Agentic Access
  operation_count: 1
  slug: agify-io-agentic-access
  summary_line: 1 operation
api_count: 2
apis:
- description: Predict the age of a person based on their first name. Returns an estimated age, data count used for the prediction, and optionally a country-localized estimate. Supports single name and batch request
  name: Agify.io Predict Age API
  slug: predict-age-api
- baseURL: https://api.agify.io
  baseurl_source: declared
  description: Predict a person's age from their first name
  name: Agify.io Age Prediction API
  slug: agify-io-age-prediction-api
artifact_total: 28
collections:
- collection_type: open
  name: Agify.io Age Prediction API
  slug: open-agify-io-age-prediction-api
common:
- group: operate
  href: https://artifacts.apis.io/agify-io/rate-limits/agify-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agify-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/agify-io/rules/agify-io-rules.yml
  title: ''
  type: Spectral
  url: rules/agify-io-rules.yml
- group: design
  href: https://artifacts.apis.io/agify-io/rules/agify-io-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/agify-io-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/agify-io/json-ld/agify-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agify-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/agify-io/vocabulary/agify-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agify-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agify-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agify-io/data-model/agify-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agify-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/agify-io/cli/agify-io-cli.yml
  title: ''
  type: CLI
  url: cli/agify-io-cli.yml
- group: auth
  href: https://artifacts.apis.io/agify-io/authentication/agify-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agify-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/agify-io/errors/agify-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agify-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agify-io/conformance/agify-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agify-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agify-io/llms/agify-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agify-io-llms.txt
- group: build
  href: https://artifacts.apis.io/agify-io/mcp/agify-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/agify-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/agify-io/mcp/agify-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agify-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/agify-io/hosts/agify-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agify-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/agify-io/integrations/agify-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/agify-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/agify-io/packages/agify-io-packages.yml
  title: ''
  type: SDKs
  url: packages/agify-io-packages.yml
- group: build
  href: https://artifacts.apis.io/agify-io/packages/agify-io-packages.yml
  title: ''
  type: Packages
  url: packages/agify-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agify.io/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agify.io/legal/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://agify.io/login
- group: docs
  title: ''
  type: APIReference
  url: https://agify.io/documentation/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://agify.io/documentation/mcp/claude-code
- group: commercial
  href: https://artifacts.apis.io/agify-io/plans/agify-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agify-io-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/agify-io/finops/agify-io-finops.yml
  title: ''
  type: FinOps
  url: finops/agify-io-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.agify.io/
- group: agent
  href: https://artifacts.apis.io/agify-io/agentic-access/agify-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agify-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/agify-io/security/agify-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agify-io-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://agify.io/
- group: docs
  title: ''
  type: Documentation
  url: https://agify.io/documentation
- group: commercial
  title: ''
  type: Pricing
  url: https://agify.io/#pricing
- group: operate
  title: ''
  type: RateLimits
  url: ''
- group: agent
  title: ''
  type: LlmsText
  url: https://agify.io/llms.txt
coverage:
  checked: '2026-12-07'
  detail: API reference page is a JavaScript‑rendered HTML site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://agify.io/documentation/api/reference
  reason: js-rendered-docs
  state: unreadable
created: '2025-01-07'
description: Agify.io is a simple REST API that predicts the age of a person based on their first name. Using a large dataset of name-age associations, it returns an estimated age along with a count of how many data points were used and the name's country-localized variant when a country code is provided. Supports batch requests for up to 10 names per call. Used for demographics research, content personalization, and marketing segmentation.
examples:
- key_count: 4
  name: Agify.io Age Prediction Example
  slug: agify-io-age-prediction-example
features:
- description: Estimates a person's age from their first name using a large statistical dataset of name-age associations.
  name: Name-Based Age Prediction
- description: Accepts an optional ISO 3166-1 country code to return country-specific age predictions for the given name.
  name: Country Localization
- description: Supports up to 10 names per API request using array parameter syntax for efficient bulk predictions.
  name: Batch Processing
- description: Returns X-Rate-Limit-Limit, X-Rate-Limit-Remaining, and X-Rate-Limit-Reset headers to track API usage and quota.
  name: Rate Limit Headers
- description: Free access for up to 100 requests per day without an API key, making it easy to evaluate the service.
  name: Free Tier
finops:
- has_sources: false
  method: generated
  name: Agify.io Finops
  primary_unit: request
  service_category: API
  slug: agify-io-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/agify-io.png
integrations:
- description: Sibling API that predicts gender based on first name — commonly used alongside Agify for demographic profiling.
  name: Genderize.io
- description: Sibling API that predicts nationality from first name, completing a demographic analysis trifecta with Agify and Genderize.
  name: Nationalize.io
json_schemas:
- name: AgePrediction
  property_count: 4
  slug: agify-io-age-prediction
json_structures:
- name: Agify.io Age Prediction Structure
  property_count: 4
  slug: agify-io-age-prediction-structure
jsonld:
- class_count: 2
  name: Agify Io Context
  property_count: 3
  slug: agify-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.agify.io over HTTP; 1 tool listed.
  name: Agify.io MCP Server
  slug: agify-io
modified: '2026-05-19'
name: Agify.io
nav: Providers
network: true
overview: 'Agify.io is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Age Prediction API, and 1 more. Tagged areas include Age Prediction, Name Analysis, Demographics, REST API, and No‑code Integration.


  The Agify.io catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Agify.io''s developer surface includes CLI, authentication, API reference, getting-started guide, developer portal, documentation, pricing, and 25 more developer resources.'
plans:
- name: Agify.io Plans Pricing
  plan_count: 3
  slug: agify-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Agify.io Rate Limits
  slug: agify-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Agify.io — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: agify-io-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Agify.io API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: agify-io-rules
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 39.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.67
  coverage:
    artifact_dirs: 31
    catalog_earned: 62.4
    catalog_earned_first_party: 0.0
    catalog_gap: 52.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 23.4
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 39.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/agify-io/agify-io-2026-06-20T170134.png
security:
- kind: authentication
  name: Agify.io Authentication
  slug: agify-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Agify.io Domain Security
  slug: agify-io-domain-security
  summary_line: TLSv1.2 · DNSSEC
skill_count: 1
skills:
- name: predict-age
  slug: agify-io-predict-age
  url: https://artifacts.apis.io/agify-io/skills/agify-io-predict-age.md
slug: agify-io
tags:
- Age Prediction
- Name Analysis
- Demographics
- REST API
- No‑code Integration
- Analytics
use_cases:
- description: Analyze name datasets to estimate age distributions across a user base for research and analytics purposes.
  name: Demographics Research
- description: Tailor content or product recommendations based on estimated age derived from a user's provided first name.
  name: Content Personalization
- description: Segment leads and customers by estimated age group for targeted marketing campaigns without requiring date-of-birth collection.
  name: Marketing Segmentation
- description: Provide age-range hints during user registration to improve form completion rates and data accuracy.
  name: Form Pre-Fill Assistance
website: https://www.agify.io/
---
