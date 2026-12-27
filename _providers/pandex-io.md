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
  trial: false
  try_now: true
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Pandex Agentic Access
  operation_count: 7
  slug: pandex-io-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: Remote MCP server over streamable HTTP with six read-only tools (search, get_document, get_outline, get_citations, get_changes, list_sources) that take the same arguments as the HTTP API and answer wi
  name: Pandex MCP Server
  slug: pandex-mcp-server
- baseURL: https://api.pandex.io
  baseurl_source: declared
  description: What a key has used and may use.
  name: Pandex Key API
  slug: pandex-io-key-api
- baseURL: https://api.pandex.io
  baseurl_source: declared
  description: Search, read and follow the law.
  name: Pandex Law API
  slug: pandex-io-law-api
- baseURL: https://api.pandex.io
  baseurl_source: declared
  description: What is held.
  name: Pandex Sources API
  slug: pandex-io-sources-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/pandex-io/agentic-access/pandex-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pandex-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pandex-io/rate-limits/pandex-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pandex-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pandex-io/plans/pandex-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pandex-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pandex-io/rules/pandex-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pandex-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pandex-io/json-ld/pandex-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pandex-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/pandex-io/vocabulary/pandex-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pandex-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pandex-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pandex-io/data-model/pandex-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pandex-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/pandex-io/conventions/pandex-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pandex-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pandex-io/security/pandex-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pandex-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/pandex-io/lifecycle/pandex-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pandex-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pandex-io/errors/pandex-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pandex-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pandex-io/conformance/pandex-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pandex-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pandex-io/llms/pandex-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pandex-io-llms.txt
- group: build
  href: https://artifacts.apis.io/pandex-io/mcp/pandex-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pandex-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pandex-io/mcp/pandex-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pandex-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/pandex-io/hosts/pandex-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pandex-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pandex-io/integrations/pandex-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pandex-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pandex-io/vendors/pandex-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pandex-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/pandex-io/packages/pandex-io-packages.yml
  title: ''
  type: SDKs
  url: packages/pandex-io-packages.yml
- group: build
  href: https://artifacts.apis.io/pandex-io/packages/pandex-io-packages.yml
  title: ''
  type: Packages
  url: packages/pandex-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.pandex.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pandex.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pandex.io/api-reference/introduction/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pandex.io/quickstart/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pandex-io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pandex.io/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.pandex.io/key
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pandex.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pandex.io/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.pandex.io/security
- group: operate
  title: ''
  type: Support
  url: https://www.pandex.io/sla
- group: other
  title: ''
  type: DataProcessing
  url: https://www.pandex.io/dpa
- group: auth
  href: https://artifacts.apis.io/pandex-io/authentication/pandex-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pandex-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pandex-io/security/pandex-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pandex-io-domain-security.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://www.pandex.io/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.pandex.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.pandex.io/dpa
- group: other
  title: ''
  type: DataResidency
  url: https://www.pandex.io/security
created: '2026-12-25'
description: 'Pandex serves official legal texts for AI agents and developers: national legislation with every past version and the decisions of the highest courts, collected directly from the governments, parliaments and courts that publish them, Europe first. A REST API under https://api.pandex.io/v1 and a remote MCP server at https://api.pandex.io/mcp search passages, read a law or article as it stood on any date, follow the citation graph and track changes to the law. Pandex is a Dutch sole proprietorship (eenmanszaak) based in Warnsveld, the Netherlands, hosted entirely in the EU.'
image: https://www.pandex.io/opengraph-image?f007541399af398c
json_schemas:
- name: ChangesAnswer
  property_count: 8
  slug: pandex-io-changes-answer
- name: CiteAnswer
  property_count: 10
  slug: pandex-io-cite-answer
- name: DocAnswer
  property_count: 22
  slug: pandex-io-doc-answer
- name: OutlineAnswer
  property_count: 5
  slug: pandex-io-outline-answer
- name: SearchAnswer
  property_count: 9
  slug: pandex-io-search-answer
- name: Usage
  property_count: 13
  slug: pandex-io-usage
jsonld:
- class_count: 13
  name: Pandex Io Context
  property_count: 93
  slug: pandex-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.pandex.io over streamable HTTP requiring an API key; 6 tools listed.
  name: Pandex MCP Server
  slug: io-pandex-law
modified: '2026-12-25'
name: Pandex
nav: Providers
network: true
overview: 'Pandex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Key API, Law API, Sources API, and 1 more. Tagged areas include Legal, Legislation, Case Law, Legal Research, and MCP.


  The Pandex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pandex''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, support, authentication, and 32 more developer resources.'
plans:
- name: Pandex Plans Pricing
  plan_count: 6
  slug: pandex-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 8
  name: Pandex Rate Limits
  slug: pandex-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Pandex API Rules
  rule_count: 60
  severity_counts:
    error: 56
    hint: 0
    info: 3
    warn: 1
  slug: pandex-io-rules
score:
  band: strong
  composite: 64.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.7
      facet: regulatory
      mean: 13.3
      score: 44.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.36
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 83.5
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 44.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pandex Authentication
  slug: pandex-io-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Pandex Domain Security
  slug: pandex-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Pandex Vulnerability Disclosure
  slug: pandex-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: pandex-io-find-leading-decisions
  slug: pandex-io-find-leading-decisions
  url: https://artifacts.apis.io/pandex-io/skills/pandex-io-find-leading-decisions.md
- name: pandex-io-follow-changes-to-the-law
  slug: pandex-io-follow-changes-to-the-law
  url: https://artifacts.apis.io/pandex-io/skills/pandex-io-follow-changes-to-the-law.md
- name: pandex-io-read-law-on-a-past-day
  slug: pandex-io-read-law-on-a-past-day
  url: https://artifacts.apis.io/pandex-io/skills/pandex-io-read-law-on-a-past-day.md
slug: pandex-io
tags:
- Legal
- Legislation
- Case Law
- Legal Research
- MCP
- AI Agents
- Open Government Data
- Compliance
website: https://www.pandex.io/
---
