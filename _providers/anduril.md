---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 3
  name: Anduril Industries Agentic Access
  operation_count: 29
  slug: anduril-agentic-access
  summary_line: 29 operations · 19 acting · 3 human-in-the-loop
api_count: 2
apis:
- description: The Lattice SDK provides programmatic access to Anduril's Lattice platform so partners can publish entities, issue tasks to connected agents, and exchange binary objects across a shared mission data f
  name: Anduril Lattice SDK
  slug: lattice-sdk
- baseURL: https://developer.anduril.com
  baseurl_source: declared
  description: Publish, query, override, and stream entities in the Lattice data fabric.
  name: Anduril Industries Entities API
  slug: anduril-entities-api
- baseURL: https://developer.anduril.com
  baseurl_source: declared
  description: Upload, fetch, list, and delete distributed binary objects.
  name: Anduril Industries Objects API
  slug: anduril-objects-api
- baseURL: https://developer.anduril.com
  baseurl_source: declared
  description: Create, update, query, cancel, and stream tasks; agent-side listen/stream endpoints.
  name: Anduril Industries Tasks API
  slug: anduril-tasks-api
- baseURL: https://developer.anduril.com
  baseurl_source: declared
  description: Token issuance for client-credentials authentication.
  name: Anduril Industries O Auth API
  slug: anduril-oauth-api
- baseURL: https://developer.anduril.com
  baseurl_source: declared
  description: The video API from Anduril Industries — 4 operation(s) for video.
  name: Anduril Industries Video API
  slug: anduril-video-api
artifact_total: 36
collections:
- collection_type: open
  name: Anduril Lattice REST Entities API
  slug: open-anduril-entities-api
- collection_type: open
  name: Anduril Lattice REST Entities OAuth API
  slug: open-anduril-oauth-api
- collection_type: open
  name: Anduril Lattice REST Entities Objects API
  slug: open-anduril-objects-api
- collection_type: open
  name: Anduril Lattice REST Entities Tasks API
  slug: open-anduril-tasks-api
- collection_type: open
  name: Anduril Lattice REST API
  slug: open-anduril
common:
- group: operate
  href: https://artifacts.apis.io/anduril/changelog/anduril-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/anduril-changelog.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.anduril.com/news
- group: design
  href: https://artifacts.apis.io/anduril/rules/anduril-rules.yml
  title: ''
  type: Spectral
  url: rules/anduril-rules.yml
- group: design
  href: https://artifacts.apis.io/anduril/json-ld/anduril-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/anduril-context.jsonld
- group: design
  href: https://artifacts.apis.io/anduril/vocabulary/anduril-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/anduril-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/anduril/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/anduril/data-model/anduril-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anduril-data-model.yml
- group: auth
  href: https://artifacts.apis.io/anduril/security/anduril-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/anduril-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/anduril/errors/anduril-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anduril-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anduril/conformance/anduril-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anduril-conformance.yml
- group: agent
  href: https://artifacts.apis.io/anduril/llms/anduril-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anduril-llms.txt
- group: auth
  href: https://artifacts.apis.io/anduril/well-known/anduril-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/anduril-security.txt
- group: auth
  href: https://artifacts.apis.io/anduril/well-known/anduril-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/anduril-developer-security.txt
- group: agent
  href: https://artifacts.apis.io/anduril/well-known/anduril-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anduril-well-known.yml
- group: other
  href: https://artifacts.apis.io/anduril/hosts/anduril-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anduril-hosts.yml
- group: build
  href: https://artifacts.apis.io/anduril/integrations/anduril-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/anduril-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/anduril/vendors/anduril-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anduril-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anduril.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anduril.com/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.anduril.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.anduril.com/guides/getting-started/set-up
- group: other
  href: https://artifacts.apis.io/anduril/capabilities/anduril-capability-edges.yml
  title: Anduril Industries Business Capability Map
  type: CapabilityMap
  url: capabilities/anduril-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/anduril/plans/anduril-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anduril-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/anduril/rate-limits/anduril-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anduril-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/anduril/finops/anduril-finops.yml
  title: ''
  type: FinOps
  url: finops/anduril-finops.yml
- group: agent
  href: https://artifacts.apis.io/anduril/agentic-access/anduril-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anduril-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/anduril/security/anduril-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anduril-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/anduril/security/anduril-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anduril-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/anduril/authentication/anduril-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anduril-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.anduril.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.anduril.com/
- group: other
  title: ''
  type: Lattice
  url: https://www.anduril.com/lattice/
- group: build
  title: ''
  type: LatticeSDK
  url: https://www.anduril.com/lattice/lattice-sdk/
- group: company
  title: ''
  type: Careers
  url: https://www.anduril.com/careers/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/anduril
- group: start
  title: ''
  type: SchemaRegistry
  url: https://buf.build/anduril/lattice-sdk
- group: company
  title: ''
  type: Blog
  url: https://www.anduril.com/feed.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/anduril/lattice-sdk-ai
created: '2026-05-23'
description: 'Anduril Industries builds AI-defined defense products that pair purpose-built hardware with the Lattice software platform to give operators a unified, machine-speed view of the battlespace. The company''s portfolio spans autonomous air, ground, and maritime systems (Ghost, Anvil, Bolt, ALTIUS, Dive-LD, Roadrunner) along with command-and-control software and counter-UAS systems. Lattice OS is the connective tissue: it ingests sensor and effector data across vendors and exposes it as a common data fabric for both Anduril operators and partner developers. A public Lattice Developer Portal and multi-language SDKs (Python, Go, Java, JavaScript) document the Entities, Tasks, and Objects APIs for partners integrating sensors, effectors, and mission applications. Access to live Lattice environments is partner-gated and subject to U.S. export controls (ITAR/EAR).'
finops:
- has_sources: false
  method: generated
  name: Anduril Industries Finops
  primary_unit: ''
  service_category: API
  slug: anduril-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/anduril.png
json_schemas:
- name: CreateEgressStreamRequest
  property_count: 3
  slug: anduril-create-egress-stream-request
- name: CreateEgressStreamResponse
  property_count: 3
  slug: anduril-create-egress-stream-response
- name: CreateIngressStreamRequest
  property_count: 5
  slug: anduril-create-ingress-stream-request
- name: CreateIngressStreamResponse
  property_count: 3
  slug: anduril-create-ingress-stream-response
- name: Entity
  property_count: 39
  slug: anduril-entity
- name: ListEgressStreamsResponse
  property_count: 2
  slug: anduril-list-egress-streams-response
- name: ListIngressStreamsResponse
  property_count: 2
  slug: anduril-list-ingress-streams-response
- name: oauth_getToken_Response_200
  property_count: 6
  slug: anduril-oauth-get-token-response-200
- name: TaskCreation
  property_count: 12
  slug: anduril-task-creation
- name: Task
  property_count: 18
  slug: anduril-task
- name: TaskStreamRequest
  property_count: 8
  slug: anduril-task-stream-request
- name: Tasks_streamManualControlFrames_Response_200
  property_count: 0
  slug: anduril-tasks-stream-manual-control-frames-response-200
jsonld:
- class_count: 120
  name: Anduril Context
  property_count: 237
  slug: anduril-context
layout: provider
modified: '2026-05-23'
name: Anduril Industries
nav: Providers
network: true
overview: 'Anduril Industries publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Entities API, Objects API, Tasks API, and 3 more. Tagged areas include Defense, Autonomy, Lattice, Command and Control, and C2.


  The Anduril Industries catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Anduril Industries'' developer surface includes changelog, getting-started guide, authentication, GitHub presence, engineering blog, and 33 more developer resources.'
plans:
- name: Anduril Industries Plans Pricing
  plan_count: 1
  slug: anduril-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: Anduril Industries Rate Limits
  slug: anduril-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Anduril Industries API Rules
  rule_count: 59
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 11
  slug: anduril-rules
scopes:
- name: Anduril Industries Scopes
  scope_count: 0
  slug: anduril-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.04
  coverage:
    artifact_dirs: 32
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 74.4
    developer_ergonomics: 52.9
    discoverability: 85.7
    operational_transparency: 33.3
  previous_composite: 52.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/anduril/anduril-2026-06-20T171951.png
security:
- kind: authentication
  name: Anduril Industries Authentication
  slug: anduril-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Anduril Industries Domain Security
  slug: anduril-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Anduril Industries Vulnerability Disclosure
  slug: anduril-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: anduril-create-and-manage-task
  slug: anduril-create-and-manage-task
  url: https://artifacts.apis.io/anduril/skills/anduril-create-and-manage-task.md
- name: anduril-manage-entity
  slug: anduril-manage-entity
  url: https://artifacts.apis.io/anduril/skills/anduril-manage-entity.md
- name: anduril-video-egress-stream-management
  slug: anduril-video-egress-stream-management
  url: https://artifacts.apis.io/anduril/skills/anduril-video-egress-stream-management.md
slug: anduril
tags:
- Defense
- Autonomy
- Lattice
- Command and Control
- C2
- Sensors
- Effectors
- Counter-UAS
- Unmanned Systems
- Mission Software
- Edge AI
- ITAR
website: https://www.anduril.com/
---
