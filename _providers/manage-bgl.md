---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Manage BGL Agentic Access
  operation_count: 20
  slug: manage-bgl-agentic-access
  summary_line: 20 operations · 12 acting
api_count: 1
apis:
- baseURL: https://app.jadediabetes.com/api/1.0
  baseurl_source: declared
  conformant_ops: 0
  description: Account creation, login, token, and session operations
  name: Manage BGL Authentication API
  slug: manage-bgl-authentication-api
- baseURL: https://app.jadediabetes.com/api/1.0
  baseurl_source: declared
  conformant_ops: 0
  description: Creating, updating, deleting, and extracting diabetes log data
  name: Manage BGL Logs API
  slug: manage-bgl-logs-api
- baseURL: https://app.jadediabetes.com/api/1.0
  baseurl_source: declared
  description: Subscriber-only BGL prediction and dose features
  name: Manage BGL Predictions API
  slug: manage-bgl-predictions-api
- baseURL: https://app.jadediabetes.com/api/1.0
  baseurl_source: declared
  conformant_ops: 0
  description: User ratios and configuration
  name: Manage BGL Settings API
  slug: manage-bgl-settings-api
- baseURL: https://app.jadediabetes.com/api/1.0
  baseurl_source: declared
  conformant_ops: 0
  description: Health checks and operational status
  name: Manage BGL System API
  slug: manage-bgl-system-api
artifact_total: 16
collections:
- collection_type: open
  name: Jade Diabetes REST Authentication API
  slug: open-manage-bgl-authentication-api
- collection_type: open
  name: Jade Diabetes REST Authentication Logs API
  slug: open-manage-bgl-logs-api
- collection_type: open
  name: Jade Diabetes REST Authentication Predictions API
  slug: open-manage-bgl-predictions-api
- collection_type: open
  name: Jade Diabetes REST Authentication Settings API
  slug: open-manage-bgl-settings-api
- collection_type: open
  name: Jade Diabetes REST Authentication System API
  slug: open-manage-bgl-system-api
common:
- group: company
  title: ''
  type: Blog
  url: https://jadediabetes.com/blog/
- group: agent
  href: https://artifacts.apis.io/manage-bgl/agentic-access/manage-bgl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/manage-bgl-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://jadediabetes.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://jadediabetes.com/api/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://jadediabetes.com/api/api-rest/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://jadediabetes.com/api/api-rest/index.html
- group: start
  title: ''
  type: Sandbox
  url: https://app.jadediabetes.com/api/sample.html
- group: commercial
  title: ''
  type: Pricing
  url: https://jadediabetes.com/subscribe/index.html
- group: start
  title: ''
  type: SignUp
  url: https://jadediabetes.com/subscribe/index.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jadediabetes.com/policy-privacy/index.html
- group: operate
  title: ''
  type: Support
  url: https://jadediabetes.com/contact/index.html
- group: operate
  title: ''
  type: HelpCenter
  url: https://jadediabetes.com/faq/index.html
- group: auth
  title: ''
  type: Compliance
  url: https://jadediabetes.com/policy-hipaa-phi/index.html
- group: auth
  href: https://artifacts.apis.io/manage-bgl/authentication/manage-bgl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/manage-bgl-authentication.yml
- group: design
  href: https://artifacts.apis.io/manage-bgl/conventions/manage-bgl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/manage-bgl-conventions.yml
- group: design
  href: https://artifacts.apis.io/manage-bgl/errors/manage-bgl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/manage-bgl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/manage-bgl/lifecycle/manage-bgl-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/manage-bgl-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/manage-bgl/conformance/manage-bgl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/manage-bgl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/manage-bgl/mcp/manage-bgl-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/manage-bgl-mcp.yml
- group: agent
  href: https://artifacts.apis.io/manage-bgl/llms/manage-bgl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/manage-bgl-llms.txt
- group: agent
  href: https://artifacts.apis.io/manage-bgl/well-known/manage-bgl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/manage-bgl-well-known.yml
- group: auth
  href: https://artifacts.apis.io/manage-bgl/security/manage-bgl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manage-bgl-domain-security.yml
- group: design
  href: https://artifacts.apis.io/manage-bgl/data-model/manage-bgl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/manage-bgl-data-model.yml
- group: agent
  href: https://artifacts.apis.io/manage-bgl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/manage-bgl/overlays/manage-bgl-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/manage-bgl-overlay.yaml
created: '2026-07-17'
description: Manage BGL is the diabetes-management platform from Jade Diabetes, a Melbourne, Australia company whose iOS and Android app helps people with Type 1, Type 1.5, Type 2, gestational, and LADA diabetes track blood glucose levels and calculate insulin doses. Jade tracks 64 types of diabetes data, calculates doses from carbohydrates, protein, fat, fiber, insulin-on-board and personalized factors, and offers a prediction engine that forecasts blood sugar hours ahead. It integrates with Dexcom, FreeStyle Libre, NightScout, fitness and food apps, and more than 60 diabetic devices, and supports live data sharing with care teams for remote patient monitoring. Jade exposes a public REST API (v1.0) so developers and partners can read and write diabetes data securely.
image: https://jadediabetes.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Manage BGL
nav: Providers
network: true
overview: 'Manage BGL publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Authentication API, Logs API, Predictions API, and 2 more. Tagged areas include Company, Diabetes, Health, Healthcare, and Digital Health.


  The Manage BGL catalog on APIs.io includes 1 Spectral governance ruleset.


  Manage BGL''s developer surface includes engineering blog, API reference, documentation, sandbox, pricing, signup flow, support, and 18 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Manage BGL API Rules
  rule_count: 48
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 2
  slug: manage-bgl-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.56
      facet: regulatory
      mean: 12.1
      score: 15.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.37
  coverage:
    artifact_dirs: 21
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 0.0
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/manage-bgl/manage-bgl-2026-07-25T230015.png
security:
- kind: authentication
  name: Manage BGL Authentication
  slug: manage-bgl-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Manage BGL Domain Security
  slug: manage-bgl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Authenticate, log a reading, and extract diabetes data
  slug: manage-bgl-log-and-extract
  url: https://artifacts.apis.io/manage-bgl/skills/manage-bgl-log-and-extract.md
- name: Retrieve blood-glucose predictions for a subscriber
  slug: manage-bgl-predict-bgl
  url: https://artifacts.apis.io/manage-bgl/skills/manage-bgl-predict-bgl.md
slug: manage-bgl
tags:
- Company
- Diabetes
- Health
- Healthcare
- Digital Health
- Insulin
- Blood Glucose
- Remote Patient Monitoring
- Telehealth
- REST API
website: https://jadediabetes.com
---
