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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    pagination_ratio: false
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
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Salesforce Net Zero Cloud Agentic Access
  operation_count: 16
  slug: salesforce-net-zero-cloud-agentic-access
  summary_line: 16 operations · 7 acting
api_count: 1
apis:
- description: API endpoints for carbon footprint calculations, emission factors, and sustainability metrics aggregation. Enables retrieval of emission factors and calculation of CO2e from activity data.
  name: Carbon Accounting API
  slug: carbon-accounting-api
- description: API for accessing and managing sustainability data including energy consumption, waste management, water usage, and renewable energy tracking.
  name: Sustainability Data API
  slug: sustainability-data-api
- baseURL: https://yourinstance.my.salesforce.com/services/data/v59.0/
  baseurl_source: declared
  description: Carbon emission record management
  name: Salesforce Net Zero Cloud Carbon Emissions API
  phrasing_intents:
  - id: listCarbonEmissions
    intent: List carbon emissions records
    question: How much scope 1, 2 and 3 emissions did we track last year?
  - id: createCarbonEmission
    intent: Record a greenhouse gas emission
    question: How do I record a new emission from a specific source?
  - id: getCarbonEmission
    intent: Get a carbon emissions record
    question: What scope and quantity does one emission record show?
  - id: updateCarbonEmission
    intent: Correct or extend an emission record
    question: Can I correct the quantity on an emission record?
  - id: deleteCarbonEmission
    intent: Delete a carbon emissions record
    question: Can I remove an emission record by mistake?
  phrasing_ops: 5
  slug: salesforce-net-zero-cloud-carbon-emissions-api
- baseURL: https://yourinstance.my.salesforce.com/services/data/v59.0/
  baseurl_source: declared
  description: Emission factor data and calculations
  name: Salesforce Net Zero Cloud Emission Factors API
  phrasing_intents:
  - id: listEmissionFactors
    intent: List CO2 emission factors
    question: What CO2 equivalent factors are available for a region?
  phrasing_ops: 1
  slug: salesforce-net-zero-cloud-emission-factors-api
- baseURL: https://yourinstance.my.salesforce.com/services/data/v59.0/
  baseurl_source: declared
  description: Energy usage tracking and management
  name: Salesforce Net Zero Cloud Energy Consumption API
  phrasing_intents:
  - id: listEnergyConsumption
    intent: List energy consumption records
    question: How much electricity and gas did my facilities use last year?
  - id: createEnergyConsumption
    intent: Record energy consumption
    question: How do I log a facility's electricity usage for a year?
  - id: getEnergyConsumption
    intent: Get an energy consumption record
    question: What details are stored on one energy consumption record?
  phrasing_ops: 3
  slug: salesforce-net-zero-cloud-energy-consumption-api
- baseURL: https://yourinstance.my.salesforce.com/services/data/v59.0/
  baseurl_source: declared
  description: Environmental, Social, and Governance reporting
  name: Salesforce Net Zero Cloud ESG Reporting API
  phrasing_intents:
  - id: querySustainabilityData
    intent: Run a SOQL query over sustainability data
    question: How do I pull carbon emissions and energy data from Net Zero Cloud with a custom SOQL query?
  phrasing_ops: 1
  slug: salesforce-net-zero-cloud-esg-reporting-api
- baseURL: https://yourinstance.my.salesforce.com/services/data/v59.0/
  baseurl_source: declared
  description: Net zero and sustainability target management
  name: Salesforce Net Zero Cloud Sustainability Goals API
  phrasing_intents:
  - id: listSustainabilityGoals
    intent: List sustainability goals and net zero targets
    question: What net zero targets and sustainability goals have we set?
  - id: createSustainabilityGoal
    intent: Create a sustainability goal
    question: How do I set a new net zero target with a reduction percentage?
  phrasing_ops: 2
  slug: salesforce-net-zero-cloud-sustainability-goals-api
- baseURL: https://yourinstance.my.salesforce.com/services/data/v59.0/
  baseurl_source: declared
  description: Waste and recycling data management
  name: Salesforce Net Zero Cloud Waste Management API
  phrasing_intents:
  - id: listWasteDisposalRecords
    intent: List waste disposal records
    question: How much landfill, recycling and composting waste did we dispose of each year?
  - id: createWasteDisposalRecord
    intent: Record waste disposal
    question: How do I record that a factory disposed of 200 kg of landfill waste?
  phrasing_ops: 2
  slug: salesforce-net-zero-cloud-waste-management-api
- baseURL: https://yourinstance.my.salesforce.com/services/data/v59.0/
  baseurl_source: declared
  description: Water consumption tracking
  name: Salesforce Net Zero Cloud Water Usage API
  phrasing_intents:
  - id: listWaterWithdrawalRecords
    intent: List water withdrawal and consumption records
    question: How much water has my facility drawn from municipal, groundwater or rainwater sources?
  - id: createWaterWithdrawalRecord
    intent: Record a water withdrawal
    question: How do I record a facility's water withdrawal from a source?
  phrasing_ops: 2
  slug: salesforce-net-zero-cloud-water-usage-api
artifact_total: 40
collections:
- collection_type: postman
  name: Salesforce Net Zero Cloud REST Carbon Emissions API
  slug: postman-salesforce-net-zero-cloud-carbon-emissions-api
- collection_type: postman
  name: Salesforce Net Zero Cloud REST Carbon Emissions Emission Factors API
  slug: postman-salesforce-net-zero-cloud-emission-factors-api
- collection_type: postman
  name: Salesforce Net Zero Cloud REST Carbon Emissions Energy Consumption API
  slug: postman-salesforce-net-zero-cloud-energy-consumption-api
- collection_type: postman
  name: Salesforce Net Zero Cloud REST Carbon Emissions ESG Reporting API
  slug: postman-salesforce-net-zero-cloud-esg-reporting-api
- collection_type: postman
  name: Salesforce Net Zero Cloud REST Carbon Emissions Sustainability Goals API
  slug: postman-salesforce-net-zero-cloud-sustainability-goals-api
- collection_type: postman
  name: Salesforce Net Zero Cloud REST Carbon Emissions Waste Management API
  slug: postman-salesforce-net-zero-cloud-waste-management-api
- collection_type: postman
  name: Salesforce Net Zero Cloud REST Carbon Emissions Water Usage API
  slug: postman-salesforce-net-zero-cloud-water-usage-api
- collection_type: open
  name: Salesforce Net Zero Cloud REST Carbon Emissions API
  slug: open-salesforce-net-zero-cloud-carbon-emissions-api
- collection_type: open
  name: Salesforce Net Zero Cloud REST Carbon Emissions Emission Factors API
  slug: open-salesforce-net-zero-cloud-emission-factors-api
- collection_type: open
  name: Salesforce Net Zero Cloud REST Carbon Emissions Energy Consumption API
  slug: open-salesforce-net-zero-cloud-energy-consumption-api
- collection_type: open
  name: Salesforce Net Zero Cloud REST Carbon Emissions ESG Reporting API
  slug: open-salesforce-net-zero-cloud-esg-reporting-api
- collection_type: open
  name: Salesforce Net Zero Cloud REST API
  slug: open-salesforce-net-zero-cloud-rest-api
- collection_type: open
  name: Salesforce Net Zero Cloud REST Carbon Emissions Sustainability Goals API
  slug: open-salesforce-net-zero-cloud-sustainability-goals-api
- collection_type: open
  name: Salesforce Net Zero Cloud REST Carbon Emissions Waste Management API
  slug: open-salesforce-net-zero-cloud-waste-management-api
- collection_type: open
  name: Salesforce Net Zero Cloud REST Carbon Emissions Water Usage API
  slug: open-salesforce-net-zero-cloud-water-usage-api
common:
- group: commercial
  href: https://artifacts.apis.io/salesforce-net-zero-cloud/plans/salesforce-net-zero-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salesforce-net-zero-cloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/salesforce-net-zero-cloud/rate-limits/salesforce-net-zero-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/salesforce-net-zero-cloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/salesforce-net-zero-cloud/finops/salesforce-net-zero-cloud-finops.yml
  title: ''
  type: FinOps
  url: finops/salesforce-net-zero-cloud-finops.yml
- group: other
  href: https://artifacts.apis.io/salesforce-net-zero-cloud/capabilities/salesforce-net-zero-cloud-capability-edges.yml
  title: Salesforce Net Zero Cloud Business Capability Map
  type: CapabilityMap
  url: capabilities/salesforce-net-zero-cloud-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.salesforce.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/salesforce-net-zero-cloud/overview
- group: agent
  href: https://artifacts.apis.io/salesforce-net-zero-cloud/agentic-access/salesforce-net-zero-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/salesforce-net-zero-cloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/salesforce-net-zero-cloud/security/salesforce-net-zero-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salesforce-net-zero-cloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/salesforce-net-zero-cloud/authentication/salesforce-net-zero-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/salesforce-net-zero-cloud-authentication.yml
- group: auth
  href: https://artifacts.apis.io/salesforce-net-zero-cloud/scopes/salesforce-net-zero-cloud-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/salesforce-net-zero-cloud-scopes.yml
- group: company
  title: ''
  type: Blog
  url: https://developer.salesforce.com/blogs/feed
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.salesforce.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://trailhead.salesforce.com/content/learn/modules/net-zero-cloud-basics
- group: auth
  title: ''
  type: Authentication
  url: https://developer.salesforce.com/docs/atlas.en-us.api_rest.meta/api_rest/intro_oauth_and_connected_apps.htm
- group: operate
  title: ''
  type: StatusPage
  url: https://status.salesforce.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.salesforce.com/company/legal/agreements/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salesforce.com/company/privacy/
- group: learn
  title: ''
  type: Trailhead Learning
  url: https://trailhead.salesforce.com/content/learn/trails/get-started-with-net-zero-cloud
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://help.salesforce.com/s/articleView?id=release-notes.salesforce_release_notes.htm
- group: operate
  title: ''
  type: Support
  url: https://help.salesforce.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/salesforce
- group: design
  href: https://artifacts.apis.io/salesforce-net-zero-cloud/rules/salesforce-net-zero-cloud-rules.yml
  title: ''
  type: SpectralRules
  url: rules/salesforce-net-zero-cloud-rules.yml
- group: docs
  href: https://artifacts.apis.io/salesforce-net-zero-cloud/json-schema/salesforce-net-zero-cloud-carbon-emission-schema.json
  title: Carbon Emission Schema
  type: JSONSchema
  url: json-schema/salesforce-net-zero-cloud-carbon-emission-schema.json
- group: docs
  href: https://artifacts.apis.io/salesforce-net-zero-cloud/json-schema/salesforce-net-zero-cloud-sustainability-goal-schema.json
  title: Sustainability Goal Schema
  type: JSONSchema
  url: json-schema/salesforce-net-zero-cloud-sustainability-goal-schema.json
- group: design
  href: https://artifacts.apis.io/salesforce-net-zero-cloud/json-ld/salesforce-net-zero-cloud-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/salesforce-net-zero-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/salesforce-net-zero-cloud/vocabulary/salesforce-net-zero-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/salesforce-net-zero-cloud-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/salesforce-net-zero-cloud/privacy/salesforce-net-zero-cloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/salesforce-net-zero-cloud-privacy-policy.yml
created: '2024'
description: The Salesforce Net Zero Cloud API enables organizations to track, analyze, and report on their carbon emissions and sustainability data. It provides programmatic access to environmental data, carbon accounting, and ESG reporting capabilities including Scope 1, 2, and 3 emissions tracking, energy consumption, waste management, water usage, and sustainability goal management.
examples:
- key_count: 7
  name: Salesforce Net Zero Cloud Create Carbon Emission Example
  slug: salesforce-net-zero-cloud-create-carbon-emission-example
- key_count: 7
  name: Salesforce Net Zero Cloud List Sustainability Goals Example
  slug: salesforce-net-zero-cloud-list-sustainability-goals-example
finops:
- has_sources: true
  method: derived
  name: Salesforce Net Zero Cloud Finops
  primary_unit: user
  service_category: ''
  slug: salesforce-net-zero-cloud-finops
  template: false
image: https://www.salesforce.com/content/dam/web/en_us/www/images/logo-salesforce.svg
json_schemas:
- name: Salesforce Net Zero Cloud Carbon Emission
  property_count: 14
  slug: salesforce-net-zero-cloud-carbon-emission
- name: Salesforce Net Zero Cloud Sustainability Goal
  property_count: 10
  slug: salesforce-net-zero-cloud-sustainability-goal
json_structures:
- name: Salesforce Net Zero Cloud Carbon Emission Structure
  property_count: 0
  slug: salesforce-net-zero-cloud-carbon-emission-structure
jsonld:
- class_count: 0
  name: Salesforce Net Zero Cloud Context
  property_count: 26
  slug: salesforce-net-zero-cloud-context
layout: provider
modified: '2026-05-19'
name: Salesforce Net Zero Cloud
nav: Providers
network: true
overview: 'Salesforce Net Zero Cloud publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Carbon Emissions API, Emission Factors API, Energy Consumption API, and 6 more. Tagged areas include Carbon Accounting, Carbon Emissions, Climate, Environmental, and ESG.


  The Salesforce Net Zero Cloud catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Salesforce Net Zero Cloud''s developer surface includes authentication, engineering blog, getting-started guide, release notes, support, and 22 more developer resources.'
plans:
- name: Salesforce Net Zero Cloud Plans Pricing
  plan_count: 9
  slug: salesforce-net-zero-cloud-plans-pricing
- name: Salesforce Net Zero Cloud Price Estimates
  plan_count: 0
  slug: salesforce-net-zero-cloud-price-estimates
random_paper: 28
rate_limits:
- limit_count: 1
  name: Salesforce Net Zero Cloud Rate Limits
  slug: salesforce-net-zero-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Salesforce Net Zero Cloud — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: salesforce-net-zero-cloud-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 9
  extends: []
  name: Salesforce Net Zero Cloud API Rules
  rule_count: 9
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 4
  slug: salesforce-net-zero-cloud-rules
scopes:
- name: Salesforce Net Zero Cloud Scopes
  scope_count: 1
  slug: salesforce-net-zero-cloud-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.52
  coverage:
    artifact_dirs: 27
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 23.5
    contract_quality: 64.6
    developer_ergonomics: 50.0
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/salesforce-net-zero-cloud/salesforce-net-zero-cloud-2026-06-20T193349.png
security:
- kind: authentication
  name: Salesforce Net Zero Cloud Authentication
  slug: salesforce-net-zero-cloud-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Salesforce Net Zero Cloud Domain Security
  slug: salesforce-net-zero-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: salesforce-net-zero-cloud
tags:
- Carbon Accounting
- Carbon Emissions
- Climate
- Environmental
- ESG
- Net Zero
- Sustainability
website: https://www.salesforce.com/
---
