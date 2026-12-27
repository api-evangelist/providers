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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 1
  name: FluoTest Agentic Access
  operation_count: 4
  slug: fluotest-com-agentic-access
  summary_line: 4 operations · 2 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://fluotest.com
  baseurl_source: declared
  description: Model Context Protocol Streamable HTTP transport.
  name: FluoTest MCP API
  slug: fluotest-com-mcp-api
- baseURL: https://fluotest.com
  baseurl_source: declared
  description: Service health.
  name: FluoTest Status API
  slug: fluotest-com-status-api
artifact_total: 15
asyncapis:
- description: ''
  name: Fluotest Com Webhooks
  slug: fluotest-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/fluotest-com/capabilities/fluotest-com-capability-edges.yml
  title: FluoTest Business Capability Map
  type: CapabilityMap
  url: capabilities/fluotest-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fluotest-com/agentic-access/fluotest-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fluotest-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fluotest-com/plans/fluotest-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fluotest-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fluotest-com/rules/fluotest-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fluotest-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fluotest-com/json-ld/fluotest-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fluotest-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fluotest-com/vocabulary/fluotest-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fluotest-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fluotest-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fluotest-com/asyncapi/fluotest-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fluotest-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fluotest-com/data-model/fluotest-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fluotest-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/fluotest-com/changelog/fluotest-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fluotest-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/fluotest-com/authentication/fluotest-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fluotest-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/fluotest-com/errors/fluotest-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fluotest-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fluotest-com/conformance/fluotest-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fluotest-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fluotest-com/llms/fluotest-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fluotest-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fluotest-com/well-known/fluotest-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fluotest-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fluotest-com/hosts/fluotest-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fluotest-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fluotest-com/vendors/fluotest-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fluotest-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://fluotest.com/en/integrations/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fluotest.com/en/terms
- group: operate
  title: ''
  type: Support
  url: https://fluotest.com/en/help
- group: auth
  title: ''
  type: Security
  url: https://fluotest.com/en/security
- group: operate
  title: ''
  type: Roadmap
  url: https://fluotest.com/en/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fluotest.com/en/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://fluotest.com/en/press
- group: start
  title: ''
  type: Login
  url: https://fluotest.com/en/auth/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://fluotest.com/en/changelog
- group: company
  title: ''
  type: Blog
  url: https://fluotest.com/en/blog
- group: docs
  title: ''
  type: APIReference
  url: https://fluotest.com/en/docs/api-reference
- group: auth
  href: https://artifacts.apis.io/fluotest-com/scopes/fluotest-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fluotest-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/fluotest-com/security/fluotest-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fluotest-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fluotest-com/security/fluotest-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fluotest-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fluotest.com/
- group: docs
  title: ''
  type: Documentation
  url: https://fluotest.com/en/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://fluotest.com/en/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://fluotest.com/en
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://fluotest.com/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://fluotest.com/openapi.json
  - status: 401
    url: https://fluotest.com/api/mcp
  - status: 200
    url: https://fluotest.com/
  reason: partner-login
  state: gated
created: '2026-11-08'
description: FluoTest provides a free, no‑code quiz builder that lets users create interactive quizzes with customizable scoring and branching logic. Users can design quizzes that automatically calculate results, display personalized feedback, and guide participants to next steps. The platform is marketed as forever free, targeting educators, marketers, and developers who need quick, embeddable quiz solutions without writing code.
image: https://fluotest.com/en/opengraph-image
json_schemas:
- name: Health
  property_count: 3
  slug: fluotest-com-health
- name: JsonRpcRequest
  property_count: 4
  slug: fluotest-com-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: fluotest-com-json-rpc-response
jsonld:
- class_count: 6
  name: Fluotest Com Context
  property_count: 18
  slug: fluotest-com-context
layout: provider
modified: '2026-11-08'
name: FluoTest
nav: Providers
network: true
overview: 'FluoTest publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: MCP API and Status API. Tagged areas include Company, Quiz, No-Code, Education, and Marketing.


  The FluoTest catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FluoTest''s developer surface includes changelog, authentication, support, engineering blog, API reference, documentation, pricing, and 29 more developer resources.'
plans:
- name: FluoTest Plans Pricing
  plan_count: 3
  slug: fluotest-com-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: FluoTest API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: fluotest-com-rules
scopes:
- name: FluoTest Scopes
  scope_count: 3
  slug: fluotest-com-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 18.4
      score: 42.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.28
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 75.6
    developer_ergonomics: 48.3
    discoverability: 85.7
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 42.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fluotest-com/fluotest-com-2026-12-08T210135.png
security:
- kind: authentication
  name: FluoTest Authentication
  slug: fluotest-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FluoTest Domain Security
  slug: fluotest-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: FluoTest Vulnerability Disclosure
  slug: fluotest-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: getting-started
  slug: fluotest-com-getting-started
  url: https://artifacts.apis.io/fluotest-com/skills/fluotest-com-getting-started.md
slug: fluotest-com
tags:
- Company
- Quiz
- No-Code
- Education
- Marketing
website: https://fluotest.com/
---
