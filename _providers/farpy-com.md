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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: Farpy Agentic Access
  operation_count: 16
  slug: farpy-com-agentic-access
  summary_line: 16 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.farpy.com/v1
  baseurl_source: declared
  description: The Api Keys API from Farpy — 2 operation(s) for api keys.
  name: Farpy Api Keys API
  slug: farpy-com-api-keys-api
- baseURL: https://api.farpy.com/v1
  baseurl_source: declared
  description: The Capabilities API from Farpy — 1 operation(s) for capabilities.
  name: Farpy Capabilities API
  slug: farpy-com-capabilities-api
- baseURL: https://api.farpy.com/v1
  baseurl_source: declared
  description: The Health API from Farpy — 1 operation(s) for health.
  name: Farpy Health API
  slug: farpy-com-health-api
- baseURL: https://api.farpy.com/v1
  baseurl_source: declared
  description: The Limits API from Farpy — 1 operation(s) for limits.
  name: Farpy Limits API
  slug: farpy-com-limits-api
- baseURL: https://api.farpy.com/v1
  baseurl_source: declared
  description: The Pricing API from Farpy — 1 operation(s) for pricing.
  name: Farpy Pricing API
  slug: farpy-com-pricing-api
- baseURL: https://api.farpy.com/v1
  baseurl_source: declared
  description: The Renders API from Farpy — 8 operation(s) for renders.
  name: Farpy Renders API
  slug: farpy-com-renders-api
- baseURL: https://api.farpy.com/v1
  baseurl_source: declared
  description: The Workspace API from Farpy — 1 operation(s) for workspace.
  name: Farpy Workspace API
  slug: farpy-com-workspace-api
artifact_total: 23
asyncapis:
- description: ''
  name: Farpy Com Webhooks
  slug: farpy-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/farpy-com/capabilities/farpy-com-capability-edges.yml
  title: Farpy Business Capability Map
  type: CapabilityMap
  url: capabilities/farpy-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/farpy-com/agentic-access/farpy-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/farpy-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/farpy-com/rules/farpy-com-rules.yml
  title: ''
  type: Spectral
  url: rules/farpy-com-rules.yml
- group: design
  href: https://artifacts.apis.io/farpy-com/json-ld/farpy-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/farpy-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/farpy-com/vocabulary/farpy-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/farpy-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/farpy-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/farpy-com/asyncapi/farpy-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/farpy-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/farpy-com/data-model/farpy-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/farpy-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/farpy-com/conventions/farpy-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/farpy-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/farpy-com/conventions/farpy-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/farpy-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/farpy-com/authentication/farpy-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/farpy-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/farpy-com/errors/farpy-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/farpy-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/farpy-com/conformance/farpy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/farpy-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/farpy-com/llms/farpy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/farpy-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/farpy-com/well-known/farpy-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/farpy-com-security.txt
- group: agent
  href: https://artifacts.apis.io/farpy-com/well-known/farpy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/farpy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/farpy-com/hosts/farpy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/farpy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/farpy-com/vendors/farpy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/farpy-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://farpy.com/api/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://farpy.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.farpy.com/
- group: auth
  title: ''
  type: Security
  url: https://farpy.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://farpy.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://farpy.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://farpy.com/signin
- group: docs
  title: ''
  type: Documentation
  url: https://farpy.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://farpy.com/api/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://farpy.com/api/
- group: auth
  href: https://artifacts.apis.io/farpy-com/security/farpy-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/farpy-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/farpy-com/security/farpy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farpy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://farpy.com/
created: '2026-11-08'
description: Farpy provides distributed GPU rendering power for everyone, offering verified compute results through a server‑authoritative locked‑quote system. Users can submit Blender jobs (1–10 frames per job) and receive finished renders, with limited availability and a focus on high‑quality Cycles CUDA output.
image: https://farpy.com/opengraph-image?52dd9b82fa7566b7
json_schemas:
- name: ApiKeyCreated
  property_count: 5
  slug: farpy-com-api-key-created
- name: Capabilities
  property_count: 10
  slug: farpy-com-capabilities
- name: Health
  property_count: 3
  slug: farpy-com-health
- name: Limits
  property_count: 9
  slug: farpy-com-limits
- name: PreflightRequest
  property_count: 5
  slug: farpy-com-preflight-request
- name: Pricing
  property_count: 6
  slug: farpy-com-pricing
- name: RenderUploadRequest
  property_count: 3
  slug: farpy-com-render-upload-request
- name: WorkspaceRenders
  property_count: 2
  slug: farpy-com-workspace-renders
jsonld:
- class_count: 15
  name: Farpy Com Context
  property_count: 43
  slug: farpy-com-context
layout: provider
modified: '2026-11-08'
name: Farpy
nav: Providers
network: true
overview: 'Farpy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Api Keys API, Capabilities API, Health API, and 4 more. Tagged areas include Company, GPU, Rendering, Blender, and Cloud.


  The Farpy catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Farpy''s developer surface includes authentication, pricing, documentation, getting-started guide, API reference, and 26 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Farpy API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 2
  slug: farpy-com-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.91
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 66.1
    developer_ergonomics: 41.3
    discoverability: 83.9
    operational_transparency: 31.0
  previous_composite: 48.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Farpy Authentication
  slug: farpy-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Farpy Domain Security
  slug: farpy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Farpy Vulnerability Disclosure
  slug: farpy-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: farpy-com-create-render
  slug: farpy-com-create-render
  url: https://artifacts.apis.io/farpy-com/skills/farpy-com-create-render.md
slug: farpy-com
tags:
- Company
- GPU
- Rendering
- Blender
- Cloud
website: https://farpy.com/
---
