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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 39.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Detections.ai Agentic Access
  operation_count: 28
  slug: detectionsai-agentic-access
  summary_line: 28 operations · 16 acting
api_count: 3
apis:
- baseURL: https://detections.ai
  baseurl_source: declared
  description: The Authentication API from Detections.ai, for authentication.
  name: Detections.ai Authentication API
  slug: detectionsai-authentication-api
- baseURL: https://detections.ai
  baseurl_source: declared
  description: The Community webhooks API from Detections.ai, for community webhooks.
  name: Detections.ai Community webhooks API
  slug: detectionsai-community-webhooks-api
- baseURL: https://detections.ai
  baseurl_source: declared
  description: The Nightwatch webhooks API from Detections.ai, for nightwatch webhooks.
  name: Detections.ai Nightwatch webhooks API
  slug: detectionsai-nightwatch-webhooks-api
- baseURL: https://detections.ai
  baseurl_source: declared
  description: The Projects API from Detections.ai, for projects.
  name: Detections.ai Projects API
  slug: detectionsai-projects-api
- baseURL: https://detections.ai
  baseurl_source: declared
  description: The Saved filter webhooks API from Detections.ai, for saved filter webhooks.
  name: Detections.ai Saved filter webhooks API
  slug: detectionsai-saved-filter-webhooks-api
- baseURL: https://detections.ai
  baseurl_source: declared
  description: The Tasks API from Detections.ai, for tasks.
  name: Detections.ai Tasks API
  slug: detectionsai-tasks-api
- baseURL: https://detections.ai/api/v1-beta
  baseurl_source: declared
  description: The Nightwatch API from Detections.ai, for nightwatch.
  name: Detections.ai Nightwatch API
  slug: detectionsai-nightwatch-api
- baseURL: https://detections.ai/api/v1-beta
  baseurl_source: declared
  description: The Webhooks API from Detections.ai, for webhooks.
  name: Detections.ai Webhooks API
  slug: detectionsai-webhooks-api
artifact_total: 25
asyncapis:
- description: ''
  name: Detectionsai Webhooks
  slug: detectionsai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/detectionsai/agentic-access/detectionsai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/detectionsai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/detectionsai/rate-limits/detectionsai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/detectionsai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/detectionsai/plans/detectionsai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/detectionsai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/detectionsai/rules/detectionsai-rules.yml
  title: ''
  type: Spectral
  url: rules/detectionsai-rules.yml
- group: design
  href: https://artifacts.apis.io/detectionsai/json-ld/detectionsai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/detectionsai-context.jsonld
- group: design
  href: https://artifacts.apis.io/detectionsai/vocabulary/detectionsai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/detectionsai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/detectionsai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/detectionsai/asyncapi/detectionsai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/detectionsai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/detectionsai/data-model/detectionsai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/detectionsai-data-model.yml
- group: design
  href: https://artifacts.apis.io/detectionsai/conventions/detectionsai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/detectionsai-conventions.yml
- group: design
  href: https://artifacts.apis.io/detectionsai/conventions/detectionsai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/detectionsai-conventions.yml
- group: start
  href: https://artifacts.apis.io/detectionsai/sandbox/detectionsai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/detectionsai-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://detections.ai/trust
- group: auth
  href: https://artifacts.apis.io/detectionsai/security/detectionsai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/detectionsai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/detectionsai/lifecycle/detectionsai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/detectionsai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/detectionsai/errors/detectionsai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/detectionsai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/detectionsai/errors/detectionsai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/detectionsai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/detectionsai/conformance/detectionsai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/detectionsai-conformance.yml
- group: other
  href: https://artifacts.apis.io/detectionsai/overlays/detectionsai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/detectionsai-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/detectionsai/well-known/detectionsai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/detectionsai-security.txt
- group: agent
  href: https://artifacts.apis.io/detectionsai/well-known/detectionsai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/detectionsai-well-known.yml
- group: other
  href: https://artifacts.apis.io/detectionsai/hosts/detectionsai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/detectionsai-hosts.yml
- group: build
  href: https://artifacts.apis.io/detectionsai/integrations/detectionsai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/detectionsai-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/detectionsai/authentication/detectionsai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/detectionsai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/detectionsai/security/detectionsai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/detectionsai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/detectionsai/security/detectionsai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/detectionsai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/detectionsai/security/detectionsai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/detectionsai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://detections.ai
- group: docs
  title: ''
  type: Documentation
  url: https://detections.ai/resources/guides
- group: company
  title: ''
  type: Blog
  url: https://detections.ai/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://detections.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://detections.ai/login?screen_hint=signup
- group: start
  title: ''
  type: Login
  url: https://detections.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://detections.ai/terms/full
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://detections.ai/policies/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/detectionsai/
created: '2026-12-15'
description: Detections.ai (Detections AI, operated by System Two Security, Inc.) is a community platform for detection engineers to build, share and investigate threat detections, combining threat hunting, detection coverage tracking and detection work in one place. The Community tier is free; the Enterprise tier adds Nightwatch autonomous threat hunting, private workspaces, SIEM deployment, coverage tracking, and an API and MCP server for integrating with a security organization's workflows.
image: https://detections.ai/icons/og-card.png
json_schemas:
- name: PublicCreateProjectRequest
  property_count: 3
  slug: detectionsai-public-create-project-request
- name: PublicCreateWebhookRequest
  property_count: 5
  slug: detectionsai-public-create-webhook-request
- name: PublicNightwatchFindingSiemLinkRequest
  property_count: 3
  slug: detectionsai-public-nightwatch-finding-siem-link-request
- name: PublicSubscribeWebhookRequest
  property_count: 4
  slug: detectionsai-public-subscribe-webhook-request
- name: PublicTestWebhookRequest
  property_count: 3
  slug: detectionsai-public-test-webhook-request
- name: PublicTestWebhookUrlRequest
  property_count: 5
  slug: detectionsai-public-test-webhook-url-request
jsonld:
- class_count: 86
  name: Detectionsai Context
  property_count: 129
  slug: detectionsai-context
layout: provider
modified: '2026-12-15'
name: Detections.ai
nav: Providers
network: true
overview: 'Detections.ai publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Authentication API, Community webhooks API, Nightwatch webhooks API, and 5 more. Tagged areas include Company, Cybersecurity, Detection Engineering, Threat Hunting, and Threat Intelligence.


  The Detections.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Detections.ai''s developer surface includes sandbox, authentication, documentation, engineering blog, pricing, signup flow, and 30 more developer resources.'
plans:
- name: Detections.ai Plans Pricing
  plan_count: 2
  slug: detectionsai-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 6
  name: Detections.ai Rate Limits
  slug: detectionsai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Detections.ai API Rules
  rule_count: 59
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 6
  slug: detectionsai-rules
score:
  band: strong
  composite: 59.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.94
      facet: regulatory
      mean: 15.1
      score: 34.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.92
  coverage:
    artifact_dirs: 29
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.9
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 78.9
    developer_ergonomics: 32.0
    discoverability: 82.1
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Detections.ai Authentication
  slug: detectionsai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Detections.ai Domain Security
  slug: detectionsai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Detections.ai Vulnerability Disclosure
  slug: detectionsai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Detections.ai Trust Center
  slug: detectionsai-trust-center
  summary_line: SOC 2
skill_count: 1
skills:
- name: open-in-defender-advanced-hunting
  slug: open-in-defender-advanced-hunting
slug: detectionsai
tags:
- Company
- Cybersecurity
- Detection Engineering
- Threat Hunting
- Threat Intelligence
- SIEM
- Security Operations
- MCP
website: https://detections.ai
---
