---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: GetFacade Agentic Access
  operation_count: 46
  slug: getfacade-ai-agentic-access
  summary_line: 46 operations · 20 acting
api_count: 1
apis:
- baseURL: https://api.getfacade.ai/api/v1
  baseurl_source: declared
  description: The account behind the key. Its language, and the capabilities it holds.
  name: GetFacade Account API
  slug: getfacade-ai-account-api
- baseURL: https://api.getfacade.ai/api/v1
  baseurl_source: declared
  description: The PDF album (blueprint document). The design documented for the crew that builds it, with materials, build-up and norms.
  name: GetFacade Albums API
  slug: getfacade-ai-albums-api
- baseURL: https://api.getfacade.ai/api/v1
  baseurl_source: declared
  description: Houses the agent designs. Everything else hangs off a building.
  name: GetFacade Buildings API
  slug: getfacade-ai-buildings-api
- baseURL: https://api.getfacade.ai/api/v1
  baseurl_source: declared
  description: A design groups a main view with the renders made from it.
  name: GetFacade Designs API
  slug: getfacade-ai-designs-api
- baseURL: https://api.getfacade.ai/api/v1
  baseurl_source: declared
  description: What the designed exterior costs, line by line, priced from the design itself.
  name: GetFacade Estimates API
  slug: getfacade-ai-estimates-api
- baseURL: https://api.getfacade.ai/api/v1
  baseurl_source: declared
  description: Reporting a defect in this API back to the people who maintain it.
  name: GetFacade Feedback API
  slug: getfacade-ai-feedback-api
- baseURL: https://api.getfacade.ai/api/v1
  baseurl_source: declared
  description: One list of everything queued across the account.
  name: GetFacade Jobs API
  slug: getfacade-ai-jobs-api
- baseURL: https://api.getfacade.ai/api/v1
  baseurl_source: declared
  description: Read-only lists the render settings take ids from - palettes, styles, materials and manufacturer products.
  name: GetFacade Reference API
  slug: getfacade-ai-reference-api
- baseURL: https://api.getfacade.ai/api/v1
  baseurl_source: declared
  description: The design worked out on one view and shown as an image. Queued, then polled.
  name: GetFacade Renders API
  slug: getfacade-ai-renders-api
- baseURL: https://api.getfacade.ai/api/v1
  baseurl_source: declared
  description: Exterior photos of a building, uploaded and validated before they can be rendered.
  name: GetFacade Views API
  slug: getfacade-ai-views-api
- baseURL: https://api.getfacade.ai/api/v1
  baseurl_source: declared
  description: What this key may still spend, whether the next paid call will be accepted, and how it refills.
  name: GetFacade Wallet API
  slug: getfacade-ai-wallet-api
artifact_total: 29
common:
- group: agent
  href: https://artifacts.apis.io/getfacade-ai/agentic-access/getfacade-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getfacade-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/getfacade-ai/plans/getfacade-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getfacade-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getfacade-ai/rules/getfacade-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/getfacade-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/getfacade-ai/json-ld/getfacade-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getfacade-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/getfacade-ai/vocabulary/getfacade-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getfacade-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getfacade-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getfacade-ai/data-model/getfacade-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getfacade-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/getfacade-ai/conventions/getfacade-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/getfacade-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/getfacade-ai/conventions/getfacade-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getfacade-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/getfacade-ai/errors/getfacade-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getfacade-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getfacade-ai/conformance/getfacade-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getfacade-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getfacade-ai/llms/getfacade-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getfacade-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/getfacade-ai/well-known/getfacade-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getfacade-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/getfacade-ai/well-known/getfacade-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getfacade-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/getfacade-ai/hosts/getfacade-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/getfacade-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/getfacade-ai/vendors/getfacade-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/getfacade-ai-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://app.getfacade.ai/legal/pricing
- group: start
  title: ''
  type: Login
  url: https://app.getfacade.ai/auth/login
- group: auth
  href: https://artifacts.apis.io/getfacade-ai/scopes/getfacade-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/getfacade-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/getfacade-ai/authentication/getfacade-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getfacade-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getfacade-ai/security/getfacade-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getfacade-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getfacade.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://getfacade.ai/agents
- group: docs
  title: ''
  type: APIReference
  url: https://getfacade.ai/openapi/agent-api.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://getfacade.ai/pro
- group: operate
  title: ''
  type: Support
  url: https://getfacade.ai/help
- group: company
  title: ''
  type: Blog
  url: https://getfacade.ai/guides
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getfacade.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getfacade.ai/terms
created: '2026-12-25'
description: GetFacade provides AI-powered exterior design for real houses. Users upload a photo of their home, specify desired changes, and the platform generates realistic redesigns, material lists, cost estimates, and detailed PDF albums for contractors. The service supports multiple languages, offers free initial designs, and paid plans for homeowners, contractors, and professionals, ensuring construction‑ready specifications without needing architectural software.
image: https://getfacade.ai/images/og/en.webp
json_schemas:
- name: AgentWallet
  property_count: 4
  slug: getfacade-ai-agent-wallet
- name: Render
  property_count: 4
  slug: getfacade-ai-render
- name: Resource
  property_count: 4
  slug: getfacade-ai-resource
- name: ToMany
  property_count: 1
  slug: getfacade-ai-to-many
- name: UploadPolicy
  property_count: 5
  slug: getfacade-ai-upload-policy
- name: Upload
  property_count: 3
  slug: getfacade-ai-upload
jsonld:
- class_count: 8
  name: Getfacade Ai Context
  property_count: 16
  slug: getfacade-ai-context
layout: provider
modified: '2026-12-25'
name: GetFacade
nav: Providers
network: true
overview: 'GetFacade publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, Albums API, Buildings API, and 8 more. Tagged areas include Company, Artificial Intelligence, Architecture, Real Estate, and Design.


  The GetFacade catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GetFacade''s developer surface includes pricing, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 22 more developer resources.'
plans:
- name: GetFacade Plans Pricing
  plan_count: 2
  slug: getfacade-ai-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: GetFacade API Rules
  rule_count: 57
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 3
  slug: getfacade-ai-rules
scopes:
- name: GetFacade Scopes
  scope_count: 1
  slug: getfacade-ai-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.42
      facet: regulatory
      mean: 15.1
      score: 31.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.62
  coverage:
    artifact_dirs: 23
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 69.4
    developer_ergonomics: 48.3
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: GetFacade Authentication
  slug: getfacade-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: GetFacade Domain Security
  slug: getfacade-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: getfacade-ai-designs-workflow
  slug: getfacade-ai-designs-workflow
  url: https://artifacts.apis.io/getfacade-ai/skills/getfacade-ai-designs-workflow.md
- name: getfacade-ai-estimate-workflow
  slug: getfacade-ai-estimate-workflow
  url: https://artifacts.apis.io/getfacade-ai/skills/getfacade-ai-estimate-workflow.md
- name: getfacade-ai-manage-view
  slug: getfacade-ai-manage-view
  url: https://artifacts.apis.io/getfacade-ai/skills/getfacade-ai-manage-view.md
- name: getfacade-ai-refill-wallet
  slug: getfacade-ai-refill-wallet
  url: https://artifacts.apis.io/getfacade-ai/skills/getfacade-ai-refill-wallet.md
- name: getfacade-ai-start-render-download
  slug: getfacade-ai-start-render-download
  url: https://artifacts.apis.io/getfacade-ai/skills/getfacade-ai-start-render-download.md
slug: getfacade-ai
tags:
- Company
- Artificial Intelligence
- Architecture
- Real Estate
- Design
website: https://getfacade.ai/
---
