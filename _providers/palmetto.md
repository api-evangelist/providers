---
access_model:
  confidence: high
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
  - sandbox
  trial: false
  try_now: true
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
    error_semantics: derived
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Submit customers, designs and pricing into Palmetto's transparent, auditable clean-energy fulfillment pipeline.
  name: Palmetto Energy Platform API
  slug: palmetto-energy-platform-api
- description: Finance solar, storage and other clean-energy projects; includes contracts, documents, organizations, users and a webhook event surface.
  name: Palmetto Finance (LightReach) API
  slug: palmetto-finance-lightreach-api
- baseURL: https://ei.palmetto.com
  baseurl_source: declared
  description: The Bem API from Palmetto — 1 operation(s) for bem.
  name: Palmetto Bem API
  phrasing_intents:
  - id: calculate_api_v0_bem_calculate_post
    intent: Calculate a site's energy, costs and emissions
    question: How much energy will a building use and produce at a given location?
  phrasing_ops: 1
  slug: palmetto-bem-api
- baseURL: https://ei.palmetto.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from Palmetto — 1 operation(s) for health.
  name: Palmetto Health API
  phrasing_intents:
  - id: health_api_v0_health_get
    intent: Check service health
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: palmetto-health-api
artifact_total: 13
asyncapis:
- description: ''
  name: Palmetto Finance Webhooks
  slug: palmetto-finance-webhooks
collections:
- collection_type: open
  name: Palmetto Energy Intelligence Bem API
  slug: open-palmetto-bem-api
- collection_type: open
  name: Palmetto Energy Intelligence Bem Health API
  slug: open-palmetto-health-api
common:
- group: commercial
  href: https://artifacts.apis.io/palmetto/plans/palmetto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/palmetto-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://palmetto.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.palmetto.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.palmetto.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.palmetto.com/energy/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://help.palmetto.com
- group: company
  title: ''
  type: Blog
  url: https://palmetto.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/palmetto
- group: operate
  title: ''
  type: StatusPage
  url: https://status.palmetto.com
- group: commercial
  title: ''
  type: Pricing
  url: https://palmetto.com/business/energy-intelligence-api
- group: start
  title: ''
  type: SignUp
  url: https://ei.docs.palmetto.com/docs/getting-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://palmetto.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://palmetto.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/palmetto/authentication/palmetto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/palmetto-authentication.yml
- group: auth
  href: https://artifacts.apis.io/palmetto/security/palmetto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/palmetto-domain-security.yml
- group: build
  href: https://artifacts.apis.io/palmetto/packages/palmetto-packages.yml
  title: ''
  type: Packages
  url: packages/palmetto-packages.yml
- group: design
  href: https://artifacts.apis.io/palmetto/components/palmetto-components.yml
  title: ''
  type: Components
  url: components/palmetto-components.yml
- group: agent
  href: https://artifacts.apis.io/palmetto/well-known/palmetto-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/palmetto-well-known.yml
- group: agent
  href: https://artifacts.apis.io/palmetto/mcp/palmetto-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/palmetto-mcp.yml
- group: agent
  href: https://artifacts.apis.io/palmetto/llms/palmetto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/palmetto-llms.txt
- group: other
  href: https://artifacts.apis.io/palmetto/overlays/palmetto-energy-intelligence-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/palmetto-energy-intelligence-overlay.yaml
- group: design
  href: https://artifacts.apis.io/palmetto/conformance/palmetto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/palmetto-conformance.yml
- group: design
  href: https://artifacts.apis.io/palmetto/errors/palmetto-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/palmetto-problem-types.yml
- group: design
  href: https://artifacts.apis.io/palmetto/lifecycle/palmetto-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/palmetto-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/palmetto/sandbox/palmetto-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/palmetto-sandbox.yml
- group: design
  href: https://artifacts.apis.io/palmetto/conventions/palmetto-conventions.yml
  title: ''
  type: Conventions
  url: conventions/palmetto-conventions.yml
- group: design
  href: https://artifacts.apis.io/palmetto/data-model/palmetto-data-model.yml
  title: ''
  type: DataModel
  url: data-model/palmetto-data-model.yml
- group: design
  href: https://artifacts.apis.io/palmetto/asyncapi/palmetto-finance-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/palmetto-finance-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/palmetto/skills/palmetto-model-home-energy.md
  title: ''
  type: AgentSkill
  url: skills/palmetto-model-home-energy.md
- group: commercial
  href: https://artifacts.apis.io/palmetto/terms/palmetto-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/palmetto-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/palmetto/privacy/palmetto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/palmetto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/palmetto/eligibility/palmetto-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/palmetto-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/palmetto/ai-preferences/palmetto-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/palmetto-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/palmetto/data-license/palmetto-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/palmetto-data-license.yml
created: '2026-07-17'
description: 'Palmetto is a clean-energy technology company that helps homeowners and partners adopt solar, HVAC, battery storage, water heaters and financing. For developers and technology partners it publishes three API products under docs.palmetto.com: the Energy Intelligence API (physics-based building energy modeling and solar simulation for any US home, down to hourly granularity and disaggregated to end use), the Energy Platform API (submit customers, designs and pricing into Palmetto''s fulfillment pipeline), and the Finance (LightReach) API for financing clean-energy projects, complete with webhooks. Backed by Social Capital.'
finops:
- has_sources: true
  method: derived
  name: Palmetto Finops
  primary_unit: ''
  service_category: ''
  slug: palmetto-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/palmetto.png
layout: provider
modified: '2026-07-20'
name: Palmetto
nav: Providers
network: true
overview: 'Palmetto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Bem API, Health API, and 2 more. Tagged areas include Company, Clean Energy, Solar, Energy, and Building Energy Modeling.


  The Palmetto catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Palmetto''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, signup flow, authentication, and 27 more developer resources.'
plans:
- name: Palmetto Plans Pricing
  plan_count: 1
  slug: palmetto-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Palmetto API Rules
  rule_count: 40
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 3
  slug: palmetto-rules
score:
  band: strong
  composite: 55.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 13.2
      score: 16.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.2
  coverage:
    artifact_dirs: 37
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 63.8
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 55.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/palmetto/palmetto-2026-08-07T191322.png
security:
- kind: authentication
  name: Palmetto Authentication
  slug: palmetto-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Palmetto Domain Security
  slug: palmetto-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: Model a home's energy with Palmetto Energy Intelligence
  slug: palmetto-model-home-energy
  url: https://artifacts.apis.io/palmetto/skills/palmetto-model-home-energy.md
slug: palmetto
tags:
- Company
- Clean Energy
- Solar
- Energy
- Building Energy Modeling
- Home Energy
- Financing
- Sustainability
website: https://palmetto.com
---
