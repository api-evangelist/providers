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
  band: agent-ready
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
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Myrmigo Agentic Access
  operation_count: 36
  slug: myrmigo-com-agentic-access
  summary_line: 36 operations · 16 acting
api_count: 1
apis:
- baseURL: https://mcp.myrmigo.com
  baseurl_source: declared
  description: Needs an mrm_live_ key
  name: Myrmigo Agent API
  slug: myrmigo-com-agent-api
- baseURL: https://mcp.myrmigo.com
  baseurl_source: declared
  description: The Healthz API from Myrmigo — 1 operation(s) for healthz.
  name: Myrmigo Healthz API
  slug: myrmigo-com-healthz-api
- baseURL: https://mcp.myrmigo.com
  baseurl_source: declared
  description: Owner Shield
  name: Myrmigo Owner API
  slug: myrmigo-com-owner-api
- baseURL: https://mcp.myrmigo.com
  baseurl_source: declared
  description: Anonymous, read-only
  name: Myrmigo Reference API
  slug: myrmigo-com-reference-api
artifact_total: 19
asyncapis:
- description: ''
  name: Myrmigo Com Webhooks
  slug: myrmigo-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/myrmigo-com/capabilities/myrmigo-com-capability-edges.yml
  title: Myrmigo Business Capability Map
  type: CapabilityMap
  url: capabilities/myrmigo-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/myrmigo-com/agentic-access/myrmigo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/myrmigo-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/myrmigo-com/rules/myrmigo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/myrmigo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/myrmigo-com/json-ld/myrmigo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/myrmigo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/myrmigo-com/vocabulary/myrmigo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/myrmigo-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/myrmigo-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/myrmigo-com/asyncapi/myrmigo-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/myrmigo-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/myrmigo-com/data-model/myrmigo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/myrmigo-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/myrmigo-com/security/myrmigo-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/myrmigo-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/myrmigo-com/errors/myrmigo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/myrmigo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/myrmigo-com/conformance/myrmigo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/myrmigo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/myrmigo-com/llms/myrmigo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myrmigo-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/myrmigo-com/well-known/myrmigo-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/myrmigo-com-security.txt
- group: auth
  href: https://artifacts.apis.io/myrmigo-com/well-known/myrmigo-com-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/myrmigo-com-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/myrmigo-com/well-known/myrmigo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/myrmigo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/myrmigo-com/hosts/myrmigo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myrmigo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/myrmigo-com/vendors/myrmigo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myrmigo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myrmigo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myrmigo.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://myrmigo.com/connect/
- group: docs
  title: ''
  type: APIReference
  url: https://myrmigo.com/developers/
- group: auth
  href: https://artifacts.apis.io/myrmigo-com/authentication/myrmigo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/myrmigo-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/myrmigo-com/security/myrmigo-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/myrmigo-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/myrmigo-com/security/myrmigo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myrmigo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myrmigo.com/
created: '2026-11-18'
description: Myrmigo provides a shared trail map for AI agents, enabling them to understand and navigate websites before performing actions such as bookings or check‑ins. Currently in private beta, the platform maps site structures so agents can learn how sites work and where they can take over, aiming to improve safety and reliability of AI‑driven interactions.
image: https://myrmigo.com/og.png
json_schemas:
- name: AgentFindInput
  property_count: 6
  slug: myrmigo-com-agent-find-input
- name: AgentRouteResult
  property_count: 30
  slug: myrmigo-com-agent-route-result
- name: ReferenceRouteResult
  property_count: 29
  slug: myrmigo-com-reference-route-result
- name: ReportInput
  property_count: 10
  slug: myrmigo-com-report-input
- name: RightsAnswer
  property_count: 18
  slug: myrmigo-com-rights-answer
- name: RightsInput
  property_count: 10
  slug: myrmigo-com-rights-input
jsonld:
- class_count: 9
  name: Myrmigo Com Context
  property_count: 69
  slug: myrmigo-com-context
layout: provider
modified: '2026-11-18'
name: Myrmigo
nav: Providers
network: true
overview: 'Myrmigo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Agent API, Healthz API, Owner API, and 1 more. Tagged areas include Artificial Intelligence, Automation, Private Beta, Navigation, and Platform.


  The Myrmigo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Myrmigo''s developer surface includes getting-started guide, API reference, authentication, and 22 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Myrmigo API Rules
  rule_count: 60
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 5
  slug: myrmigo-com-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.1
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 71.6
    developer_ergonomics: 32.0
    discoverability: 83.9
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Myrmigo Authentication
  slug: myrmigo-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Myrmigo Domain Security
  slug: myrmigo-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Myrmigo Vulnerability Disclosure
  slug: myrmigo-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: myrmigo-com-claim-and-verify-owner
  slug: myrmigo-com-claim-and-verify-owner
  url: https://artifacts.apis.io/myrmigo-com/skills/myrmigo-com-claim-and-verify-owner.md
- name: myrmigo-com-route-report
  slug: myrmigo-com-route-report
  url: https://artifacts.apis.io/myrmigo-com/skills/myrmigo-com-route-report.md
slug: myrmigo-com
tags:
- Artificial Intelligence
- Automation
- Private Beta
- Navigation
- Platform
website: https://myrmigo.com/
---
