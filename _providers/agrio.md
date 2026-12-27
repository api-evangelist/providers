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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Agrio Agentic Access
  operation_count: 3
  slug: agrio-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://agrio-api-gateway-6it0wqn1.uc.gateway.dev
  baseurl_source: declared
  description: Account credit balance and usage monitoring.
  name: agrio Balance API
  slug: agrio-balance-api
- baseURL: https://agrio-api-gateway-6it0wqn1.uc.gateway.dev
  baseurl_source: declared
  description: Supported agricultural crop types.
  name: agrio Crops API
  slug: agrio-crops-api
- baseURL: https://agrio-api-gateway-6it0wqn1.uc.gateway.dev
  baseurl_source: declared
  description: Plant disease and pest diagnosis from images.
  name: agrio Diagnose API
  slug: agrio-diagnose-api
artifact_total: 53
collections:
- collection_type: open
  name: Agrio Agriculture Balance API
  slug: open-agrio-balance-api
- collection_type: open
  name: Agrio Agriculture Balance Credit API
  slug: open-agrio-credit-api
- collection_type: open
  name: Agrio Agriculture Balance Crops API
  slug: open-agrio-crops-api
- collection_type: open
  name: Agrio Agriculture Balance Diagnose API
  slug: open-agrio-diagnose-api
- collection_type: open
  name: Agrio Agriculture Balance Diagnosis API
  slug: open-agrio-diagnosis-api
common:
- group: agent
  href: https://artifacts.apis.io/agrio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agrio/rules/agrio-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/agrio-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/agrio/rules/agrio-rules.yml
  title: ''
  type: Spectral
  url: rules/agrio-rules.yml
- group: design
  href: https://artifacts.apis.io/agrio/rules/agrio-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/agrio-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/agrio/vocabulary/agrio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agrio-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/agrio/data-model/agrio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agrio-data-model.yml
- group: design
  href: https://artifacts.apis.io/agrio/errors/agrio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agrio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agrio/conformance/agrio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agrio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agrio/llms/agrio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agrio-llms.txt
- group: other
  href: https://artifacts.apis.io/agrio/hosts/agrio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agrio-hosts.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/agrio/overview
- group: commercial
  href: https://artifacts.apis.io/agrio/plans/agrio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agrio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/agrio/rate-limits/agrio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agrio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agrio/finops/agrio-finops.yml
  title: ''
  type: FinOps
  url: finops/agrio-finops.yml
- group: other
  href: https://artifacts.apis.io/agrio/capabilities/agrio-capability-edges.yml
  title: agrio Business Capability Map
  type: CapabilityMap
  url: capabilities/agrio-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/agrio/agentic-access/agrio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agrio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/agrio/security/agrio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agrio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/agrio/authentication/agrio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agrio-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://agrio.app/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/agrio-app
- group: company
  title: ''
  type: Website
  url: https://agrio.app
- group: start
  title: ''
  type: Portal
  url: https://pro.agrio.app/image-diagnosis-api
- group: operate
  title: ''
  type: Support
  url: mailto:info@saillog.co
- group: design
  href: https://artifacts.apis.io/agrio/rules/agrio-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/agrio-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/agrio/vocabulary/agrio-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/agrio-vocabulary.yaml
coverage:
  checked: '2026-12-06'
  detail: Documentation page is HTML with JavaScript rendering and provides no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://agrio.app/Agriculture-API/
  reason: js-rendered-docs
  state: unreadable
description: Agrio is a precision plant protection solution that helps growers and crop advisors forecast, identify, and treat plant diseases, pests, and nutrient deficiencies. With Agrio APIs, developers can access AI-powered plant disease diagnosis from images, crop advisory data, weather pattern analysis, pest and disease predictions, and satellite vegetation monitoring to build accurate crop advisory tools.
examples:
- key_count: 3
  name: Agrio Credit Balance Example
  slug: agrio-credit-balance-example
- key_count: 3
  name: Agrio Crop Example
  slug: agrio-crop-example
- key_count: 2
  name: Agrio Diagnose Request Example
  slug: agrio-diagnose-request-example
- key_count: 3
  name: Agrio Diagnosis Example
  slug: agrio-diagnosis-example
- key_count: 4
  name: Agrio Diagnosis Result Example
  slug: agrio-diagnosis-result-example
- key_count: 3
  name: Agrio Error Response Example
  slug: agrio-error-response-example
- key_count: 1
  name: Agrio Supported Crops Response Example
  slug: agrio-supported-crops-response-example
features:
- description: Computer vision algorithms identify plant diseases, pests, and nutrient deficiencies from uploaded photos with confidence scores.
  name: AI Image Diagnosis
- description: Predictive algorithms forecast disease pressure before or between scouting events to enable proactive intervention.
  name: AgrioShield Pest Prediction
- description: Remote sensing AI detects vegetation issues from satellite data, enabling early detection before visible symptoms appear.
  name: Satellite Imagery Alerts
- description: Returns multiple ranked diagnoses with confidence scores, common names, and scientific names for disambiguation.
  name: Ranked Diagnoses
- description: API usage is metered using a credit system; one credit is consumed per diagnosis request.
  name: Credit-Based Usage
- description: Discoverable catalog of supported crop types for building targeted diagnosis workflows.
  name: Supported Crop Catalog
finops:
- has_sources: false
  method: generated
  name: Agrio Finops
  primary_unit: request
  service_category: API
  slug: agrio-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/agrio.png
integrations:
- description: Agrio APIs integrate weather pattern data to enhance pest and disease prediction models.
  name: Weather Data Systems
- description: Remote sensing data from satellite providers is used for vegetation monitoring and anomaly detection.
  name: Satellite Imagery Providers
json_schemas:
- name: Credit Balance
  property_count: 3
  slug: agrio-credit-balance
- name: Crop
  property_count: 3
  slug: agrio-crop
- name: Diagnose Request
  property_count: 2
  slug: agrio-diagnose-request
- name: Diagnosis Result
  property_count: 4
  slug: agrio-diagnosis-result
- name: Diagnosis
  property_count: 3
  slug: agrio-diagnosis
- name: Error Response
  property_count: 3
  slug: agrio-error-response
- name: Supported Crops Response
  property_count: 1
  slug: agrio-supported-crops-response
json_structures:
- name: Agrio Credit Balance Structure
  property_count: 3
  slug: agrio-credit-balance-structure
- name: Agrio Crop Structure
  property_count: 3
  slug: agrio-crop-structure
- name: Agrio Diagnose Request Structure
  property_count: 2
  slug: agrio-diagnose-request-structure
- name: Agrio Diagnosis Result Structure
  property_count: 4
  slug: agrio-diagnosis-result-structure
- name: Agrio Diagnosis Structure
  property_count: 3
  slug: agrio-diagnosis-structure
- name: Agrio Error Response Structure
  property_count: 3
  slug: agrio-error-response-structure
- name: Agrio Supported Crops Response Structure
  property_count: 1
  slug: agrio-supported-crops-response-structure
jsonld:
- class_count: 7
  name: Agrio Context
  property_count: 16
  slug: agrio-context
layout: provider
modified: '2026-05-19'
name: Agrio
nav: Providers
network: true
overview: 'Agrio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Balance API, Crops API, and Diagnose API. Tagged areas include Agriculture, Plant Disease, Pest Detection, Artificial Intelligence, and Crop Advisory.


  The Agrio catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Agrio''s developer surface includes authentication, engineering blog, developer portal, support, and 21 more developer resources.'
plans:
- name: Agrio Plans Pricing
  plan_count: 3
  slug: agrio-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: Agrio Rate Limits
  slug: agrio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Agrio — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: agrio-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Agrio API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: agrio-rules
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Agrio API Rules
  rule_count: 26
  severity_counts:
    error: 9
    hint: 0
    info: 2
    warn: 15
  slug: agrio-spectral-rules
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.61
  coverage:
    artifact_dirs: 32
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 31.8
    contract_quality: 75.5
    developer_ergonomics: 44.7
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 39.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agrio/agrio-2026-06-20T170436.png
security:
- kind: authentication
  name: Agrio Authentication
  slug: agrio-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Agrio Domain Security
  slug: agrio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: diagnose
  slug: agrio-diagnose-skill
  url: https://artifacts.apis.io/agrio/skills/agrio-diagnose-skill.md
slug: agrio
tags:
- Agriculture
- Plant Disease
- Pest Detection
- Artificial Intelligence
- Crop Advisory
use_cases:
- description: Embed AI plant disease diagnosis into existing crop advisory and farm management applications.
  name: Crop Advisory Tool Integration
- description: Enable agronomists and farmers to photograph plant symptoms and receive immediate AI-powered diagnosis.
  name: In-Field Disease Identification
- description: Use AgrioShield alerts to notify growers when disease or pest conditions become favorable before visible symptoms appear.
  name: Early Warning Systems
- description: Integrate Agrio diagnosis into precision agriculture platforms for targeted treatment recommendations.
  name: Precision Agriculture Platforms
- description: Access Agrio plant disease data for agricultural research and development of new advisory models.
  name: Research and Development
website: https://agrio.app
---
