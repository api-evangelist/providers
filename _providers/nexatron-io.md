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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Nexatron Agentic Access
  operation_count: 33
  slug: nexatron-io-agentic-access
  summary_line: 33 operations · 17 acting
api_count: 1
apis:
- baseURL: https://api.nexatron.io
  baseurl_source: declared
  description: The auth API from Nexatron — 2 operation(s) for auth.
  name: Nexatron Auth API
  slug: nexatron-io-auth-api
- baseURL: https://api.nexatron.io
  baseurl_source: declared
  description: The connections API from Nexatron — 9 operation(s) for connections.
  name: Nexatron Connections API
  slug: nexatron-io-connections-api
- baseURL: https://api.nexatron.io
  baseurl_source: declared
  description: The contact API from Nexatron — 1 operation(s) for contact.
  name: Nexatron Contact API
  slug: nexatron-io-contact-api
- baseURL: https://api.nexatron.io
  baseurl_source: declared
  description: The conversations API from Nexatron — 7 operation(s) for conversations.
  name: Nexatron Conversations API
  slug: nexatron-io-conversations-api
- baseURL: https://api.nexatron.io
  baseurl_source: declared
  description: The feedback API from Nexatron — 2 operation(s) for feedback.
  name: Nexatron Feedback API
  slug: nexatron-io-feedback-api
- baseURL: https://api.nexatron.io
  baseurl_source: declared
  description: The query API from Nexatron — 2 operation(s) for query.
  name: Nexatron Query API
  slug: nexatron-io-query-api
- baseURL: https://api.nexatron.io
  baseurl_source: declared
  description: The semantic API from Nexatron — 2 operation(s) for semantic.
  name: Nexatron Semantic API
  slug: nexatron-io-semantic-api
artifact_total: 23
common:
- group: operate
  title: ''
  type: Support
  url: https://nexatron.io/connectors/category/support
- group: agent
  href: https://artifacts.apis.io/nexatron-io/agentic-access/nexatron-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nexatron-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nexatron-io/rules/nexatron-io-rules.yml
  title: ''
  type: Spectral
  url: rules/nexatron-io-rules.yml
- group: design
  href: https://artifacts.apis.io/nexatron-io/json-ld/nexatron-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nexatron-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/nexatron-io/vocabulary/nexatron-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nexatron-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nexatron-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nexatron-io/data-model/nexatron-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nexatron-io-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://nexatron.io/trust
- group: auth
  href: https://artifacts.apis.io/nexatron-io/authentication/nexatron-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nexatron-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/nexatron-io/errors/nexatron-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nexatron-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nexatron-io/conformance/nexatron-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nexatron-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nexatron-io/llms/nexatron-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexatron-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/nexatron-io/well-known/nexatron-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nexatron-io-security.txt
- group: auth
  href: https://artifacts.apis.io/nexatron-io/well-known/nexatron-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nexatron-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/nexatron-io/well-known/nexatron-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nexatron-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/nexatron-io/hosts/nexatron-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nexatron-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/nexatron-io/vendors/nexatron-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nexatron-io-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://nexatron.io/connectors/webhooks
- group: auth
  title: ''
  type: Security
  url: https://nexatron.io/connectors/category/security
- group: start
  title: ''
  type: Login
  url: https://nexatron.io/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nexatron.io/admin/setup/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.nexatron.io&quot;</span
- group: auth
  href: https://artifacts.apis.io/nexatron-io/security/nexatron-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nexatron-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nexatron-io/security/nexatron-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nexatron-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nexatron-io/security/nexatron-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexatron-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nexatron.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nexatron.io/
- group: company
  title: ''
  type: Blog
  url: https://nexatron.io/blog
created: '2026-11-19'
description: Nexatron provides an enterprise context platform that connects AI agents with business systems, ensuring consistent data, approved definitions, business rules, and permissions across all interactions. The platform offers a semantic layer, connectors to over 279 systems including databases, data warehouses, and SaaS applications, and supports major AI assistants like Claude, ChatGPT, and Microsoft 365 Copilot via MCP. It emphasizes security with SOC 2 Type I, ISO 27001, GDPR alignment, and row‑level security, enabling enterprises to safely leverage AI while maintaining control over their data.
image: https://nexatron.io/opengraph-image?edee33f9b43eb8bd
json_schemas:
- name: QueryResponse
  property_count: 20
  slug: nexatron-io-app-schemas-query-query-response
- name: ConnectionResponse
  property_count: 20
  slug: nexatron-io-connection-response
- name: MessageResponse
  property_count: 21
  slug: nexatron-io-message-response
- name: MetricCreate
  property_count: 16
  slug: nexatron-io-metric-create
- name: MetricResponse
  property_count: 23
  slug: nexatron-io-metric-response
- name: MetricUpdate
  property_count: 15
  slug: nexatron-io-metric-update
jsonld:
- class_count: 45
  name: Nexatron Io Context
  property_count: 197
  slug: nexatron-io-context
layout: provider
modified: '2026-11-19'
name: Nexatron
nav: Providers
network: true
overview: 'Nexatron publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Auth API, Connections API, Contact API, and 4 more. Tagged areas include Company, Artificial Intelligence, Enterprise, Context, and Data Integration.


  The Nexatron catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nexatron''s developer surface includes support, authentication, getting-started guide, documentation, engineering blog, and 23 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Nexatron API Rules
  rule_count: 58
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 7
  slug: nexatron-io-rules
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 15.1
      score: 25.2
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 43.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.24
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 65.9
    developer_ergonomics: 45.9
    discoverability: 83.9
    operational_transparency: 16.7
  previous_composite: 48.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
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
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Nexatron Authentication
  slug: nexatron-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Nexatron Domain Security
  slug: nexatron-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nexatron Vulnerability Disclosure
  slug: nexatron-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Nexatron Trust Center
  slug: nexatron-io-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 3
skills:
- name: nexatron-io-auth-refresh-session
  slug: nexatron-io-auth-refresh-session
  url: https://artifacts.apis.io/nexatron-io/skills/nexatron-io-auth-refresh-session.md
- name: nexatron-io-create-and-test-connection
  slug: nexatron-io-create-and-test-connection
  url: https://artifacts.apis.io/nexatron-io/skills/nexatron-io-create-and-test-connection.md
- name: nexatron-io-manage-semantic-metrics
  slug: nexatron-io-manage-semantic-metrics
  url: https://artifacts.apis.io/nexatron-io/skills/nexatron-io-manage-semantic-metrics.md
slug: nexatron-io
tags:
- Company
- Artificial Intelligence
- Enterprise
- Context
- Data Integration
website: https://nexatron.io/
---
