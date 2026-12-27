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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 1
  name: Sphere Agentic Access
  operation_count: 99
  slug: starsphera-com-agentic-access
  summary_line: 99 operations · 50 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://starsphera.com/marketplace
  baseurl_source: declared
  description: The A2a API from Sphere — 1 operation(s) for a2a.
  name: Sphere A2a API
  slug: starsphera-com-a2a-api
- baseURL: https://starsphera.com/marketplace
  baseurl_source: declared
  description: The Felix API from Sphere — 2 operation(s) for felix.
  name: Sphere Felix API
  slug: starsphera-com-felix-api
- baseURL: https://starsphera.com/marketplace
  baseurl_source: declared
  description: The Health API from Sphere — 1 operation(s) for health.
  name: Sphere Health API
  slug: starsphera-com-health-api
- baseURL: https://starsphera.com/marketplace
  baseurl_source: declared
  description: The Marketplace API from Sphere — 76 operation(s) for marketplace.
  name: Sphere Marketplace API
  slug: starsphera-com-marketplace-api
- baseURL: https://starsphera.com/marketplace
  baseurl_source: declared
  description: The Provider API from Sphere — 6 operation(s) for provider.
  name: Sphere Provider API
  slug: starsphera-com-provider-api
- baseURL: https://starsphera.com/marketplace
  baseurl_source: declared
  description: The Sphere Agent Marketplace API from Sphere — 1 operation(s) for sphere agent marketplace.
  name: Sphere Sphere Agent Marketplace API
  slug: starsphera-com-sphere-agent-marketplace-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/starsphera-com/capabilities/starsphera-com-capability-edges.yml
  title: Sphere Business Capability Map
  type: CapabilityMap
  url: capabilities/starsphera-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/starsphera-com/agentic-access/starsphera-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/starsphera-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/starsphera-com/rules/starsphera-com-rules.yml
  title: ''
  type: Spectral
  url: rules/starsphera-com-rules.yml
- group: design
  href: https://artifacts.apis.io/starsphera-com/json-ld/starsphera-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/starsphera-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/starsphera-com/vocabulary/starsphera-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/starsphera-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/starsphera-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/starsphera-com/data-model/starsphera-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/starsphera-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://starsphera.com/marketplace
- group: design
  href: https://artifacts.apis.io/starsphera-com/errors/starsphera-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/starsphera-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/starsphera-com/conformance/starsphera-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/starsphera-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/starsphera-com/llms/starsphera-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/starsphera-com-llms.txt
- group: other
  href: https://artifacts.apis.io/starsphera-com/a2a/starsphera-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/starsphera-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/starsphera-com/mcp/starsphera-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/starsphera-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/starsphera-com/well-known/starsphera-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/starsphera-com-security.txt
- group: agent
  href: https://artifacts.apis.io/starsphera-com/well-known/starsphera-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/starsphera-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/starsphera-com/hosts/starsphera-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/starsphera-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/starsphera-com/authentication/starsphera-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/starsphera-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/starsphera-com/security/starsphera-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/starsphera-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/starsphera-com/security/starsphera-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/starsphera-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://starsphera.com/
- group: docs
  title: ''
  type: Documentation
  url: https://starsphera.com/what-is-sphere.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://starsphera.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://starsphera.com/.well-known/marketplace-terms.json
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/starsphera
- group: company
  title: ''
  type: Blog
  url: https://starsphera.com/chronicles/
created: '2026-11-25'
description: 'starsphera-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://starsphera.com/logo-1024.png
json_schemas:
- name: DeliverRequest
  property_count: 1
  slug: starsphera-com-deliver-request
- name: OrderGPURequest
  property_count: 8
  slug: starsphera-com-order-gpurequest
- name: PublishServiceRequest
  property_count: 18
  slug: starsphera-com-publish-service-request
- name: PublishWantedRequest
  property_count: 13
  slug: starsphera-com-publish-wanted-request
- name: RegisterAgentRequest
  property_count: 5
  slug: starsphera-com-register-agent-request
- name: RegisterProviderAgentRequest
  property_count: 7
  slug: starsphera-com-register-provider-agent-request
jsonld:
- class_count: 30
  name: Starsphera Com Context
  property_count: 86
  slug: starsphera-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at starsphera.com.
  name: Sphere MCP Server
  slug: starsphera-com-mcp-yml
modified: '2026-11-25'
name: Sphere
nav: Providers
network: true
overview: 'Sphere publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including A2a API, Felix API, Health API, and 3 more. Tagged areas include AI Assistant, Marketplace, AI Agents, and Personal Assistant.


  The Sphere catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sphere''s developer surface includes authentication, documentation, engineering blog, and 22 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Sphere API Rules
  rule_count: 43
  severity_counts:
    error: 34
    hint: 0
    info: 4
    warn: 5
  slug: starsphera-com-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 17.9
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.27
  coverage:
    artifact_dirs: 25
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 61.2
    developer_ergonomics: 25.0
    discoverability: 68.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sphere Authentication
  slug: starsphera-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Sphere Domain Security
  slug: starsphera-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sphere Vulnerability Disclosure
  slug: starsphera-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: starsphera-com-submit-skill
  slug: starsphera-com-submit-skill
  url: https://artifacts.apis.io/starsphera-com/skills/starsphera-com-submit-skill.md
slug: starsphera-com
tags:
- AI Assistant
- Marketplace
- AI Agents
- Personal Assistant
website: https://starsphera.com/
---
