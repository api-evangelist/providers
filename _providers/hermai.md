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
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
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
    markdown_negotiation: true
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Branding and marketing tools API
  name: Hermai Brand API
  slug: hermai-brand-api
- baseURL: https://api.hermai.ai
  baseurl_source: declared
  conformant_ops: 0
  description: Public schema registry lookup and schema request intake for agent workflows.
  name: Hermai Agent-Native API API
  slug: hermai-agent-native-api-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/hermai/llms/hermai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hermai-llms.txt
- group: other
  href: https://artifacts.apis.io/hermai/vendors/hermai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hermai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hermai.ai/legal/terms
- group: start
  title: ''
  type: Login
  url: https://hermai.ai/login
- group: commercial
  href: https://artifacts.apis.io/hermai/plans/hermai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hermai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hermai/rules/hermai-rules.yml
  title: ''
  type: Spectral
  url: rules/hermai-rules.yml
- group: design
  href: https://artifacts.apis.io/hermai/json-ld/hermai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hermai-context.jsonld
- group: design
  href: https://artifacts.apis.io/hermai/vocabulary/hermai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hermai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hermai/data-model/hermai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hermai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/hermai/authentication/hermai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hermai-authentication.yml
- group: design
  href: https://artifacts.apis.io/hermai/errors/hermai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hermai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hermai/conformance/hermai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hermai-conformance.yml
- group: other
  href: https://artifacts.apis.io/hermai/a2a/hermai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hermai-a2a.yml
- group: other
  href: https://artifacts.apis.io/hermai/hosts/hermai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hermai-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://hermai.ai/trust
- group: start
  title: ''
  type: Sandbox
  url: https://hermai.ai/playground
- group: commercial
  title: ''
  type: Pricing
  url: https://hermai.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hermai-ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hermai.ai/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hermai.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://hermai.ai/changelog
- group: company
  title: ''
  type: Website
  url: https://hermai.ai/
- group: auth
  href: https://artifacts.apis.io/hermai/security/hermai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hermai-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://hermai.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hermai.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/hermai/terms/hermai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hermai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hermai/privacy/hermai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hermai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hermai/eligibility/hermai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hermai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hermai/ai-preferences/hermai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hermai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hermai/data-license/hermai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hermai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hermai-ai/hermai-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.hermai.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.hermai.ai/.well-known/skills/index.json
created: '2026-10-17'
description: Hermai Brand API provides a suite of branding and marketing tools designed to help businesses create, manage, and analyze their brand assets. The platform offers APIs for logo generation, color palette selection, brand guidelines management, and performance analytics. It aims to streamline brand consistency across digital channels, enabling developers to integrate branding capabilities directly into their applications and workflows. With robust documentation and support, Hermai empowers companies to maintain a cohesive visual identity and measure brand impact effectively.
finops:
- has_sources: true
  method: derived
  name: Hermai Brand API Finops
  primary_unit: seat
  service_category: ''
  slug: hermai-finops
  template: false
image: https://hermai.ai/opengraph-image.jpg?opengraph-image.13wwxpach21ly.jpg
json_schemas:
- name: BrandDemoPending
  property_count: 3
  slug: hermai-brand-demo-pending
- name: BrandDemoRequest
  property_count: 1
  slug: hermai-brand-demo-request
- name: BrandDemoResponse
  property_count: 3
  slug: hermai-brand-demo-response
- name: BrandEnvelope
  property_count: 9
  slug: hermai-brand-envelope
- name: BrandRetrieveRequest
  property_count: 6
  slug: hermai-brand-retrieve-request
jsonld:
- class_count: 14
  name: Hermai Context
  property_count: 53
  slug: hermai-context
layout: provider
modified: '2026-10-17'
name: Hermai Brand API
nav: Providers
network: true
overview: 'Hermai Brand API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Hermai Agent-Native API API, and 1 more. Tagged areas include Company, Branding, Marketing, and Software-as-a-Service.


  The Hermai Brand API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hermai Brand API''s developer surface includes authentication, sandbox, pricing, getting-started guide, documentation, API reference, engineering blog, and 26 more developer resources.'
plans:
- name: Hermai Brand API Plans Pricing
  plan_count: 3
  slug: hermai-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Hermai Brand API API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: hermai-rules
score:
  band: developing
  composite: 53.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.32
  coverage:
    artifact_dirs: 33
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 22.0
    contract_quality: 56.8
    developer_ergonomics: 55.1
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 53.3
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hermai/hermai-2026-11-03T133352.png
security:
- kind: authentication
  name: Hermai Brand API Authentication
  slug: hermai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hermai Brand API Domain Security
  slug: hermai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hermai
tags:
- Company
- Branding
- Marketing
- Software-as-a-Service
website: https://hermai.ai/
---
