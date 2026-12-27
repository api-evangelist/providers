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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Dashform form builder platform
  name: Dashform API
  slug: dashform-api
- description: 'Dashform API as documented publicly: 13 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Dashform API
  slug: getaiform-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/getaiform-com/plans/getaiform-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getaiform-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getaiform-com/rules/getaiform-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getaiform-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getaiform-com/json-ld/getaiform-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getaiform-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getaiform-com/vocabulary/getaiform-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getaiform-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getaiform-com/data-model/getaiform-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getaiform-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/getaiform-com/conformance/getaiform-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getaiform-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getaiform-com/llms/getaiform-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getaiform-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getaiform-com/well-known/getaiform-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getaiform-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getaiform-com/hosts/getaiform-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getaiform-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getaiform-com/vendors/getaiform-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getaiform-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getaiform.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://getaiform.com/help
- group: start
  title: ''
  type: SignUp
  url: https://getaiform.com/auth/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getaiform.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://getaiform.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://getaiform.com/docs
- group: company
  title: ''
  type: Blog
  url: https://getaiform.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://getaiform.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://getaiform.com/tools/ai-onboarding-form-tool
- group: auth
  href: https://artifacts.apis.io/getaiform-com/security/getaiform-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getaiform-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getaiform.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://getaiform.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-09'
  detail: API reference page is a JavaScript-rendered SPA with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://getaiform.com/docs/api-reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: Dashform provides an AI-powered form builder that enables humans and AI agents to create, fill, and process web forms via natural language prompts. The platform offers customizable form templates, real‑time AI assistance, and integration hooks for downstream services, targeting developers, product teams, and enterprises seeking to streamline data collection and automation.
image: https://getaiform.com/og-image.png
json_schemas:
- name: GetApiV1OrganizationsResponse
  property_count: 3
  slug: getaiform-com-get-api-v1-organizations-response
- name: GetApiV1Organizations497F6Eca62764993Bfeb53Cbbbba6F08Forms492
  property_count: 3
  slug: getaiform-com-get-api-v1-organizations497-f6-eca62764993-bfeb53-cbbbba6-f08-forms492
- name: GetApiV1Organizations497F6Eca62764993Bfeb53Cbbbba6F08Respons
  property_count: 6
  slug: getaiform-com-get-api-v1-organizations497-f6-eca62764993-bfeb53-cbbbba6-f08-respons
- name: PostApiV1Organizations497F6Eca62764993Bfeb53Cbbbba6F08Forms4
  property_count: 1
  slug: getaiform-com-post-api-v1-organizations497-f6-eca62764993-bfeb53-cbbbba6-f08-forms4
- name: PostApiV1Organizations497F6Eca62764993Bfeb53Cbbbba6F08Forms42
  property_count: 15
  slug: getaiform-com-post-api-v1-organizations497-f6-eca62764993-bfeb53-cbbbba6-f08-forms42
- name: PostApiV1Organizations497F6Eca62764993Bfeb53Cbbbba6F08Forms45
  property_count: 15
  slug: getaiform-com-post-api-v1-organizations497-f6-eca62764993-bfeb53-cbbbba6-f08-forms45
jsonld:
- class_count: 14
  name: Getaiform Com Context
  property_count: 39
  slug: getaiform-com-context
layout: provider
modified: '2026-11-09'
name: Dashform
nav: Providers
network: true
overview: 'Dashform is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Forms, Automation, Integration, and Platform.


  The Dashform catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dashform''s developer surface includes support, signup flow, pricing, documentation, engineering blog, API reference, getting-started guide, and 15 more developer resources.'
plans:
- name: Dashform Plans Pricing
  plan_count: 3
  slug: getaiform-com-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Dashform API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 1
  slug: getaiform-com-rules
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 36.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.73
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 25.4
    developer_ergonomics: 41.2
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 35.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getaiform-com/getaiform-com-2026-12-08T211945.png
security:
- kind: domain-security
  name: Dashform Domain Security
  slug: getaiform-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getaiform-com
tags:
- Artificial Intelligence
- Forms
- Automation
- Integration
- Platform
- Company
website: https://getaiform.com/
---
