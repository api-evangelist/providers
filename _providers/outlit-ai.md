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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Outlit Agentic Access
  operation_count: 4
  slug: outlit-ai-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- baseURL: https://app.outlit.ai
  baseurl_source: declared
  description: The Feedback API from Outlit — 1 operation(s) for feedback.
  name: Outlit Feedback API
  slug: outlit-ai-feedback-api
- baseURL: https://app.outlit.ai
  baseurl_source: declared
  description: The I API from Outlit — 1 operation(s) for i.
  name: Outlit I API
  slug: outlit-ai-i-api
- baseURL: https://app.outlit.ai
  baseurl_source: declared
  description: The Tools API from Outlit — 1 operation(s) for tools.
  name: Outlit Tools API
  slug: outlit-ai-tools-api
- baseURL: https://app.outlit.ai
  baseurl_source: declared
  description: The Validate Api Key API from Outlit — 1 operation(s) for validate api key.
  name: Outlit Validate Api Key API
  slug: outlit-ai-validate-api-key-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/outlit-ai/capabilities/outlit-ai-capability-edges.yml
  title: Outlit Business Capability Map
  type: CapabilityMap
  url: capabilities/outlit-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/outlit-ai/agentic-access/outlit-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/outlit-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/outlit-ai/rules/outlit-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/outlit-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/outlit-ai/json-ld/outlit-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/outlit-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/outlit-ai/vocabulary/outlit-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/outlit-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/outlit-ai/data-model/outlit-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/outlit-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/outlit-ai/cli/outlit-ai-cli.yml
  title: ''
  type: CLI
  url: cli/outlit-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/outlit-ai/conventions/outlit-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/outlit-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/outlit-ai/conventions/outlit-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/outlit-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://www.outlit.ai/terms
- group: auth
  href: https://artifacts.apis.io/outlit-ai/authentication/outlit-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/outlit-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/outlit-ai/errors/outlit-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/outlit-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/outlit-ai/conformance/outlit-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/outlit-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/outlit-ai/llms/outlit-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/outlit-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/outlit-ai/a2a/outlit-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/outlit-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/outlit-ai/mcp/outlit-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/outlit-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/outlit-ai/well-known/outlit-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/outlit-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/outlit-ai/well-known/outlit-ai-outlit-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/outlit-ai-outlit-security.txt
- group: agent
  href: https://artifacts.apis.io/outlit-ai/well-known/outlit-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/outlit-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/outlit-ai/hosts/outlit-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/outlit-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/outlit-ai/vendors/outlit-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/outlit-ai-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.outlit.ai/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OutlitAI
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.outlit.ai/changelog
- group: auth
  href: https://artifacts.apis.io/outlit-ai/security/outlit-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/outlit-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/outlit-ai/security/outlit-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outlit-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.outlit.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.outlit.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.outlit.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.outlit.ai/getting-started/overview
- group: company
  title: ''
  type: Blog
  url: https://www.outlit.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.outlit.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.outlit.ai/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.outlit.ai/
created: '2026-11-20'
description: Outlit Labs Inc. provides an AI‑powered platform that helps customer‑success teams monitor, engage, and grow their accounts. By aggregating data from CRM, billing, support, and communication tools, Outlit builds a unified customer history, flags at‑risk accounts, and suggests actions to retain and expand revenue. Backed by Y Combinator, the service offers integrations with Stripe, PostHog, Slack, Gmail, Salesforce, HubSpot, and more, delivering real‑time alerts and insights to drive proactive outreach and renewal preparation.
image: https://www.outlit.ai/opengraph-image.png?opengraph-image.3577i5o3ctcse.png
json_schemas:
- name: ToolOutput_outlit_get_customer
  property_count: 18
  slug: outlit-ai-tool-output-outlit-get-customer
- name: ToolOutput_outlit_get_source
  property_count: 13
  slug: outlit-ai-tool-output-outlit-get-source
- name: ToolOutput_outlit_list_customers
  property_count: 6
  slug: outlit-ai-tool-output-outlit-list-customers
- name: ToolOutput_outlit_list_merge_suggestions
  property_count: 5
  slug: outlit-ai-tool-output-outlit-list-merge-suggestions
- name: ToolOutput_outlit_list_people
  property_count: 8
  slug: outlit-ai-tool-output-outlit-list-people
- name: ToolOutput_outlit_search_customer_context
  property_count: 4
  slug: outlit-ai-tool-output-outlit-search-customer-context
jsonld:
- class_count: 77
  name: Outlit Ai Context
  property_count: 177
  slug: outlit-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.outlit.ai.
  name: Outlit MCP Server
  slug: outlit-ai-mcp-yml
modified: '2026-11-20'
name: Outlit
nav: Providers
network: true
overview: 'Outlit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Feedback API, I API, Tools API, and 1 more. Tagged areas include Artificial Intelligence, Customer Success, Software-as-a-Service, Integration Platform, and Y Combinator.


  The Outlit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Outlit''s developer surface includes CLI, authentication, support, changelog, documentation, API reference, getting-started guide, and 27 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Outlit API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 3
  slug: outlit-ai-rules
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.52
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 67.3
    developer_ergonomics: 55.8
    discoverability: 85.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Outlit Authentication
  slug: outlit-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Outlit Domain Security
  slug: outlit-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Outlit Vulnerability Disclosure
  slug: outlit-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: outlit-ai
tags:
- Artificial Intelligence
- Customer Success
- Software-as-a-Service
- Integration Platform
- Y Combinator
website: https://www.outlit.ai/
---
