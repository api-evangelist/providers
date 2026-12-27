---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API access for All3D platform as described in the pricing page.
  name: All3D API
  slug: all3d-api-2
- baseURL: https://6iswsytfyd.execute-api.us-west-2.amazonaws.com/production/v1
  baseurl_source: declared
  description: All3D API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-07); not the provider's own document.
  name: All3D API
  slug: all3d-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/all3d/capabilities/all3d-capability-edges.yml
  title: All3D Business Capability Map
  type: CapabilityMap
  url: capabilities/all3d-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/all3d/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/all3d/rules/all3d-rules.yml
  title: ''
  type: Spectral
  url: rules/all3d-rules.yml
- group: design
  href: https://artifacts.apis.io/all3d/json-ld/all3d-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/all3d-context.jsonld
- group: design
  href: https://artifacts.apis.io/all3d/vocabulary/all3d-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/all3d-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/all3d/data-model/all3d-data-model.yml
  title: ''
  type: DataModel
  url: data-model/all3d-data-model.yml
- group: design
  href: https://artifacts.apis.io/all3d/conformance/all3d-conformance.yml
  title: ''
  type: Conformance
  url: conformance/all3d-conformance.yml
- group: other
  href: https://artifacts.apis.io/all3d/hosts/all3d-hosts.yml
  title: ''
  type: Hosts
  url: hosts/all3d-hosts.yml
- group: build
  href: https://artifacts.apis.io/all3d/integrations/all3d-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/all3d-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/all3d/vendors/all3d-vendors.yml
  title: ''
  type: Vendors
  url: vendors/all3d-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.all3d.ai
- group: commercial
  href: https://artifacts.apis.io/all3d/plans/all3d-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/all3d-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.all3d.ai/feed/
- group: company
  title: ''
  type: Website
  url: https://www.all3d.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://all3d.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://all3d.ai/how-all3d-works
- group: operate
  title: ''
  type: Support
  url: https://all3d.ai/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://app.all3d.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://all3d.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://all3d.ai/privacy
- group: agent
  href: https://artifacts.apis.io/all3d/llms/all3d-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/all3d-llms.txt
- group: auth
  href: https://artifacts.apis.io/all3d/security/all3d-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/all3d-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/all3d/terms/all3d-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/all3d-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/all3d/privacy/all3d-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/all3d-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/all3d/eligibility/all3d-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/all3d-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/all3d/ai-preferences/all3d-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/all3d-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/all3d/data-license/all3d-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/all3d-data-license.yml
coverage:
  checked: '2026-12-12'
  detail: OpenAPI spec at https://api.all3d.ai/openapi.json returns 403 Missing Authentication Token, indicating the API is behind authentication.
  evidence:
  - status: 403
    url: https://api.all3d.ai/openapi.json
  reason: auth-required
  state: gated
created: '2026-07-17'
description: ALL3D, Inc. is a San Francisco AI-powered visual content platform that replaces traditional product photography for ecommerce brands and agencies. Users upload a product photo and its real-world dimensions, build a scene from inspiration images and props, and generate 4K studio and lifestyle images, influencer/UGC-style video, editable 3D models, 360-degree spins, product configurators, and AR "view in room" experiences accurate to real-world scale. Additional tools cover magic erase, item replacement, scale adjustment, bulk generation across hundreds of SKUs, team review/approval workflows, and direct publishing to Shopify and Amazon. Enterprise plans add API access and managed services. Surfaced as a portfolio company of Bullpen Capital and enriched into the API Evangelist network.
image: https://all3d.ai/favicon.png
json_schemas:
- name: GetAiJobsJobidResponse
  property_count: 11
  slug: all3d-get-ai-jobs-jobid-response
- name: GetMaterialsMaterialidResponse
  property_count: 12
  slug: all3d-get-materials-materialid-response
- name: GetProductsIdoritemidAssetsResponse
  property_count: 9
  slug: all3d-get-products-idoritemid-assets-response
- name: GetSpreadsheetsD1Tvbjbdnc2Gbtrgyshzp87Prtu0T9F693Rf5WtapcjqE
  property_count: 4
  slug: all3d-get-spreadsheets-d1-tvbjbdnc2-gbtrgyshzp87-prtu0-t9-f693-rf5-wtapcjq-e
- name: PostAiImagesGenerationsResponse
  property_count: 11
  slug: all3d-post-ai-images-generations-response
- name: PostAiModelsGenerationsResponse
  property_count: 11
  slug: all3d-post-ai-models-generations-response
jsonld:
- class_count: 28
  name: All3D Context
  property_count: 71
  slug: all3d-context
layout: provider
modified: '2026-10-06'
name: All3D
nav: Providers
network: true
overview: 'All3D is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, 3D, E-Commerce, and Product Imagery.


  The All3D catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  All3D''s developer surface includes engineering blog, pricing, getting-started guide, support, signup flow, and 22 more developer resources.'
plans:
- name: All3D Plans Pricing
  plan_count: 7
  slug: all3d-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: All3D API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: all3d-rules
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 17.9
      score: 12.2
      weight: 0.15
    base: 35.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.63
  coverage:
    artifact_dirs: 28
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 20.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 34.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/all3d/all3d-2026-07-25T195641.png
security:
- kind: domain-security
  name: All3D Domain Security
  slug: all3d-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: all3d-create-and-check-product
  slug: all3d-create-and-check-product
  url: https://artifacts.apis.io/all3d/skills/all3d-create-and-check-product.md
- name: all3d-generate-product-images
  slug: all3d-generate-product-images
  url: https://artifacts.apis.io/all3d/skills/all3d-generate-product-images.md
- name: getting-started
  slug: all3d-getting_started
  url: https://artifacts.apis.io/all3d/skills/all3d-getting_started.md
slug: all3d
tags:
- Company
- Artificial Intelligence
- 3D
- E-Commerce
- Product Imagery
- Visualization
- Generative AI
- Augmented Reality
- Retail
- Video Generation
website: https://www.all3d.ai
---
