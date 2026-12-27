---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Syllogi Agentic Access
  operation_count: 26
  slug: syllogi-eu-agentic-access
  summary_line: 26 operations · 10 acting
api_count: 2
apis:
- baseURL: https://api.syllogi.eu
  baseurl_source: declared
  description: AI search, question answering with source references and AI summaries. Rate-limited and counted against the AI quota of the plan or the trial.
  name: Syllogi AI API
  slug: syllogi-eu-ai-api
- baseURL: https://api.syllogi.eu
  baseurl_source: declared
  description: Alert subscriptions on acts, prefixes, document types or searches, and the organisation's Atom/RSS change feed.
  name: Syllogi Alerts API
  slug: syllogi-eu-alerts-api
- baseURL: https://api.syllogi.eu
  baseurl_source: declared
  description: EU legal acts by CELEX number, the change history of the stored text and consolidated versions as valid on a day.
  name: Syllogi Documents API
  slug: syllogi-eu-documents-api
- baseURL: https://api.syllogi.eu
  baseurl_source: declared
  description: Full-text search over metadata and stored text in English and German, EuroVoc terms and collection statistics.
  name: Syllogi Search API
  slug: syllogi-eu-search-api
- baseURL: https://api.syllogi.eu
  baseurl_source: declared
  description: Signed outbound webhooks for new and changed acts.
  name: Syllogi Webhooks API
  slug: syllogi-eu-webhooks-api
- description: Read-only remote MCP server (Streamable HTTP) for AI assistants over EUR-Lex acts, consolidated versions as valid on a day, article-level comparisons and EASA rules. Requires a Bearer API token with s
  name: Syllogi MCP Server
  slug: syllogi-eu-mcp-server
- baseURL: https://api.syllogi.eu
  baseurl_source: declared
  description: Editions (revisions) of the EASA Easy Access Rules books with counts of added, modified, editorial and withdrawn rules, and the rule-level changes of an edition.
  name: Syllogi EASA API
  slug: syllogi-eu-easa-api
artifact_total: 18
asyncapis:
- description: ''
  name: Syllogi Eu Webhooks
  slug: syllogi-eu-webhooks
common:
- group: design
  href: https://artifacts.apis.io/syllogi-eu/json-ld/syllogi-eu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/syllogi-eu-context.jsonld
- group: design
  href: https://artifacts.apis.io/syllogi-eu/asyncapi/syllogi-eu-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/syllogi-eu-webhooks.yml
- group: design
  href: https://artifacts.apis.io/syllogi-eu/data-model/syllogi-eu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/syllogi-eu-data-model.yml
- group: other
  href: https://artifacts.apis.io/syllogi-eu/capabilities/syllogi-eu-capability-edges.yml
  title: Syllogi Business Capability Map
  type: CapabilityMap
  url: capabilities/syllogi-eu-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/syllogi-eu/rate-limits/syllogi-eu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/syllogi-eu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/syllogi-eu/plans/syllogi-eu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/syllogi-eu-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/syllogi-eu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/syllogi-eu/well-known/syllogi-eu-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/syllogi-eu-mcp-security.txt
- group: build
  href: https://artifacts.apis.io/syllogi-eu/integrations/syllogi-eu-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/syllogi-eu-integration-edges.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.syllogi.eu/llms.txt
- group: agent
  href: https://artifacts.apis.io/syllogi-eu/agentic-access/syllogi-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/syllogi-eu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/syllogi-eu/rules/syllogi-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/syllogi-eu-rules.yml
- group: design
  href: https://artifacts.apis.io/syllogi-eu/vocabulary/syllogi-eu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/syllogi-eu-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/syllogi-eu/security/syllogi-eu-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/syllogi-eu-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/syllogi-eu/errors/syllogi-eu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/syllogi-eu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/syllogi-eu/conformance/syllogi-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/syllogi-eu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/syllogi-eu/llms/syllogi-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/syllogi-eu-llms.txt
- group: auth
  href: https://artifacts.apis.io/syllogi-eu/well-known/syllogi-eu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/syllogi-eu-security.txt
- group: auth
  href: https://artifacts.apis.io/syllogi-eu/well-known/syllogi-eu-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/syllogi-eu-api-security.txt
- group: agent
  href: https://artifacts.apis.io/syllogi-eu/well-known/syllogi-eu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/syllogi-eu-well-known.yml
- group: other
  href: https://artifacts.apis.io/syllogi-eu/hosts/syllogi-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/syllogi-eu-hosts.yml
- group: auth
  href: https://artifacts.apis.io/syllogi-eu/authentication/syllogi-eu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/syllogi-eu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/syllogi-eu/security/syllogi-eu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/syllogi-eu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/syllogi-eu/security/syllogi-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syllogi-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.syllogi.eu
- group: docs
  title: ''
  type: Documentation
  url: https://www.syllogi.eu/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://www.syllogi.eu/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.syllogi.eu/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.syllogi.eu/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.syllogi.eu/support
- group: start
  title: ''
  type: SignUp
  url: https://www.syllogi.eu/register
- group: other
  title: ''
  type: APIsJSON
  url: https://www.syllogi.eu/apis.json
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.syllogi.eu/llms.txt
created: '2026-11-22'
description: 'EU law from official sources as an API: about 235,000 EUR-Lex acts with metadata (full text in English and German for about 88,000 of them) and about 18,000 sections of the EASA Easy Access Rules with their revision history, consolidated versions of key acts as valid on a day with article-level diffs, search and AI search with source references, alerts, signed webhooks and an Atom/RSS change feed. A legal and regulatory information service, also available as a read-only remote MCP server for AI assistants. Paid plans with a 14-day self-serve free trial.'
image: https://www.syllogi.eu/og-image.png
jsonld:
- class_count: 2
  name: Syllogi Eu Context
  property_count: 10
  slug: syllogi-eu-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.syllogi.eu over streamable HTTP requiring an API key; 6 tools listed.
  name: Syllogi MCP Server
  slug: syllogi-mcp-server
modified: '2026-12-06'
name: Syllogi
nav: Providers
network: true
overview: 'Syllogi publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including AI API, Alerts API, Documents API, and 4 more. Tagged areas include EU Law, Legislation, Search, Webhook, and Company.


  The Syllogi catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Syllogi''s developer surface includes API reference, authentication, documentation, pricing, support, signup flow, and 27 more developer resources.'
plans:
- name: Syllogi Plans Pricing
  plan_count: 2
  slug: syllogi-eu-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: Syllogi Rate Limits
  slug: syllogi-eu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: Syllogi API Rules
  rule_count: 76
  severity_counts:
    error: 71
    hint: 0
    info: 1
    warn: 4
  slug: syllogi-eu-rules
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 15.1
      score: 26.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.41
  coverage:
    artifact_dirs: 24
    catalog_earned: 66.8
    catalog_earned_first_party: 16.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 75.9
    developer_ergonomics: 29.7
    discoverability: 91.7
    operational_transparency: 35.7
  previous_composite: 47.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Syllogi Authentication
  slug: syllogi-eu-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Syllogi Domain Security
  slug: syllogi-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Syllogi Vulnerability Disclosure
  slug: syllogi-eu-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: syllogi-eu-document-qna
  slug: syllogi-eu-document-qna
  url: https://artifacts.apis.io/syllogi-eu/skills/syllogi-eu-document-qna.md
slug: syllogi-eu
tags:
- EU Law
- Legislation
- Search
- Webhook
- Company
- Legal Information
- Regulatory Change
- Aviation
- MCP
website: https://www.syllogi.eu
---
