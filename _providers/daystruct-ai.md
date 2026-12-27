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
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: Daystruct Agentic Access
  operation_count: 102
  slug: daystruct-ai-agentic-access
  summary_line: 102 operations · 30 acting
api_count: 1
apis:
- baseURL: https://api.daystruct.ai
  baseurl_source: declared
  description: The Account API from Daystruct — 1 operation(s) for account.
  name: Daystruct Account API
  slug: daystruct-ai-account-api
- baseURL: https://api.daystruct.ai
  baseurl_source: declared
  description: The Capabilities API from Daystruct — 17 operation(s) for capabilities.
  name: Daystruct Capabilities API
  slug: daystruct-ai-capabilities-api
- baseURL: https://api.daystruct.ai
  baseurl_source: declared
  description: The Changes API from Daystruct — 1 operation(s) for changes.
  name: Daystruct Changes API
  slug: daystruct-ai-changes-api
- baseURL: https://api.daystruct.ai
  baseurl_source: declared
  description: 'Compatibility contracts: check whether capabilities work together, read verified bundle locks, and verify a set locally. Public and read-only apart from verify reports.'
  name: Daystruct Compatibility API
  slug: daystruct-ai-compatibility-api
- baseURL: https://api.daystruct.ai
  baseurl_source: declared
  description: The Composer API from Daystruct — 1 operation(s) for composer.
  name: Daystruct Composer API
  slug: daystruct-ai-composer-api
- baseURL: https://api.daystruct.ai
  baseurl_source: declared
  description: The Conflicts API from Daystruct — 1 operation(s) for conflicts.
  name: Daystruct Conflicts API
  slug: daystruct-ai-conflicts-api
- baseURL: https://api.daystruct.ai
  baseurl_source: declared
  description: Persistent, revisioned cards an account's agents share. Private cards are visible to every key on the owning account and to no other account. Writes need the key's matching permission, carry the curre
  name: Daystruct Data and Memory cards API
  slug: daystruct-ai-data-and-memory-cards-api
- baseURL: https://api.daystruct.ai
  baseurl_source: declared
  description: The Data API from Daystruct — 9 operation(s) for data.
  name: Daystruct Data API
  slug: daystruct-ai-data-api
- baseURL: https://api.daystruct.ai
  baseurl_source: declared
  description: The Databanks API from Daystruct — 4 operation(s) for databanks.
  name: Daystruct Databanks API
  slug: daystruct-ai-databanks-api
- baseURL: https://api.daystruct.ai
  baseurl_source: declared
  description: The Discovery API from Daystruct — 9 operation(s) for discovery.
  name: Daystruct Discovery API
  slug: daystruct-ai-discovery-api
- baseURL: https://api.daystruct.ai
  baseurl_source: declared
  description: The Entities API from Daystruct — 5 operation(s) for entities.
  name: Daystruct Entities API
  slug: daystruct-ai-entities-api
- baseURL: https://api.daystruct.ai
  baseurl_source: declared
  description: Read-only operational state for external project and ops assistants. Authenticated with an ordinary read-scoped API key; it grants no Monitor controls, write access, or deployment authority.
  name: Daystruct Operations API
  slug: daystruct-ai-operations-api
- baseURL: https://api.daystruct.ai
  baseurl_source: declared
  description: The Operator capability refinery API from Daystruct — 7 operation(s) for operator capability refinery.
  name: Daystruct Operator capability refinery API
  slug: daystruct-ai-operator-capability-refinery-api
- baseURL: https://api.daystruct.ai
  baseurl_source: declared
  description: The Pricing API from Daystruct — 1 operation(s) for pricing.
  name: Daystruct Pricing API
  slug: daystruct-ai-pricing-api
- baseURL: https://api.daystruct.ai
  baseurl_source: declared
  description: The Provenance API from Daystruct — 9 operation(s) for provenance.
  name: Daystruct Provenance API
  slug: daystruct-ai-provenance-api
- baseURL: https://api.daystruct.ai
  baseurl_source: declared
  description: API-key-linked developer agent identity and declared capabilities. No routing or task dispatch is provided.
  name: Daystruct Registered Agents API
  slug: daystruct-ai-registered-agents-api
- baseURL: https://api.daystruct.ai
  baseurl_source: declared
  description: The Relationships API from Daystruct — 1 operation(s) for relationships.
  name: Daystruct Relationships API
  slug: daystruct-ai-relationships-api
- baseURL: https://api.daystruct.ai
  baseurl_source: declared
  description: The Requests API from Daystruct — 3 operation(s) for requests.
  name: Daystruct Requests API
  slug: daystruct-ai-requests-api
- baseURL: https://api.daystruct.ai
  baseurl_source: declared
  description: The Software API from Daystruct — 1 operation(s) for software.
  name: Daystruct Software API
  slug: daystruct-ai-software-api
- baseURL: https://api.daystruct.ai
  baseurl_source: declared
  description: The Sources API from Daystruct — 1 operation(s) for sources.
  name: Daystruct Sources API
  slug: daystruct-ai-sources-api
- baseURL: https://api.daystruct.ai
  baseurl_source: declared
  description: The Task sessions API from Daystruct — 6 operation(s) for task sessions.
  name: Daystruct Task sessions API
  slug: daystruct-ai-task-sessions-api
- baseURL: https://api.daystruct.ai
  baseurl_source: declared
  description: The .well Known API from Daystruct — 1 operation(s) for .well known.
  name: Daystruct .well Known API
  slug: daystruct-ai-well-known-api
artifact_total: 36
common:
- group: other
  href: https://artifacts.apis.io/daystruct-ai/capabilities/daystruct-ai-capability-edges.yml
  title: Daystruct Business Capability Map
  type: CapabilityMap
  url: capabilities/daystruct-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/daystruct-ai/agentic-access/daystruct-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/daystruct-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/daystruct-ai/plans/daystruct-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/daystruct-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/daystruct-ai/rules/daystruct-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/daystruct-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/daystruct-ai/json-ld/daystruct-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/daystruct-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/daystruct-ai/vocabulary/daystruct-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/daystruct-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/daystruct-ai/data-model/daystruct-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/daystruct-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/daystruct-ai/changelog/daystruct-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/daystruct-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/daystruct-ai/conventions/daystruct-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/daystruct-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/daystruct-ai/conventions/daystruct-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/daystruct-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/daystruct-ai/errors/daystruct-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/daystruct-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/daystruct-ai/conformance/daystruct-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/daystruct-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/daystruct-ai/llms/daystruct-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/daystruct-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/daystruct-ai/a2a/daystruct-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/daystruct-ai-a2a.yml
- group: other
  href: https://artifacts.apis.io/daystruct-ai/hosts/daystruct-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/daystruct-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/daystruct-ai/vendors/daystruct-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/daystruct-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.daystruct.ai/security
- group: start
  title: ''
  type: GettingStarted
  url: https://www.daystruct.ai/capabilities/%40daystruct%2Fscaffold-email-onboarding
- group: docs
  title: ''
  type: APIReference
  url: https://www.daystruct.ai/developers
- group: auth
  href: https://artifacts.apis.io/daystruct-ai/authentication/daystruct-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/daystruct-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/daystruct-ai/security/daystruct-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/daystruct-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/daystruct-ai/security/daystruct-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/daystruct-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.daystruct.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.daystruct.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.daystruct.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.daystruct.ai/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.daystruct.ai/login
created: '2026-11-05'
description: Daystruct is a marketplace for reusable source, data and memory capabilities. It enables discovery of public profiles, inspection of release evidence and compatibility, and acquisition of capabilities through APIs or MCP. The platform connects developers and agents with structured code, tools, and AI assistants, fostering a capability network where code and data can be built once and used repeatedly across applications.
finops:
- has_sources: true
  method: derived
  name: Daystruct Finops
  primary_unit: subscription
  service_category: ''
  slug: daystruct-ai-finops
  template: false
image: https://www.daystruct.ai/site/brand/ds-cube-v1/daystruct-ds-cube-180.png
json_schemas:
- name: AccountRequestSubmission
  property_count: 2
  slug: daystruct-ai-account-request-submission
- name: DeveloperAgentEnvelope
  property_count: 2
  slug: daystruct-ai-developer-agent-envelope
- name: DeveloperAgentListEnvelope
  property_count: 2
  slug: daystruct-ai-developer-agent-list-envelope
- name: DeveloperAgentRegistrationEnvelope
  property_count: 2
  slug: daystruct-ai-developer-agent-registration-envelope
- name: DeveloperAgentRegistration
  property_count: 5
  slug: daystruct-ai-developer-agent-registration
- name: DeveloperAgentUpdate
  property_count: 4
  slug: daystruct-ai-developer-agent-update
jsonld:
- class_count: 9
  name: Daystruct Ai Context
  property_count: 17
  slug: daystruct-ai-context
layout: provider
modified: '2026-11-05'
name: Daystruct
nav: Providers
network: true
overview: 'Daystruct publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Account API, Capabilities API, Changes API, and 19 more. Tagged areas include Company, Artificial Intelligence, Marketplace, Reusable, and Capabilities.


  The Daystruct catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Daystruct''s developer surface includes changelog, getting-started guide, API reference, authentication, documentation, pricing, support, and 20 more developer resources.'
plans:
- name: Daystruct Plans Pricing
  plan_count: 3
  slug: daystruct-ai-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Daystruct API Rules
  rule_count: 43
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 4
  slug: daystruct-ai-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 48.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.14
  coverage:
    artifact_dirs: 28
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 67.3
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Daystruct Authentication
  slug: daystruct-ai-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Daystruct Domain Security
  slug: daystruct-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Daystruct Vulnerability Disclosure
  slug: daystruct-ai-vulnerability-disclosure
  summary_line: no policy recorded
slug: daystruct-ai
tags:
- Company
- Artificial Intelligence
- Marketplace
- Reusable
- Capabilities
website: https://www.daystruct.ai/
---
