---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Push private documentation into the HelpAlive customer support agent.
  name: Docs API
  slug: docs-api
- baseURL: https://api.helpalive.com
  baseurl_source: declared
  description: HelpAlive API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: HelpAlive API
  slug: helpalive-com-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/helpalive-com/plans/helpalive-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/helpalive-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/helpalive-com/rules/helpalive-com-rules.yml
  title: ''
  type: Spectral
  url: rules/helpalive-com-rules.yml
- group: design
  href: https://artifacts.apis.io/helpalive-com/json-ld/helpalive-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/helpalive-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/helpalive-com/vocabulary/helpalive-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/helpalive-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/helpalive-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/helpalive-com/data-model/helpalive-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/helpalive-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/helpalive-com/changelog/helpalive-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/helpalive-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/helpalive-com/conformance/helpalive-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/helpalive-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/helpalive-com/llms/helpalive-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helpalive-com-llms.txt
- group: other
  href: https://artifacts.apis.io/helpalive-com/a2a/helpalive-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/helpalive-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/helpalive-com/mcp/helpalive-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/helpalive-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/helpalive-com/well-known/helpalive-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/helpalive-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/helpalive-com/hosts/helpalive-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/helpalive-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/helpalive-com/vendors/helpalive-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/helpalive-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://helpalive.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://app.helpalive.com/help
- group: start
  title: ''
  type: SignUp
  url: https://app.helpalive.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://helpalive.com/legal/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.helpalive.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.helpalive.com/dashboard/plans.md
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.helpalive.com/quickstart
- group: auth
  href: https://artifacts.apis.io/helpalive-com/security/helpalive-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helpalive-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://helpalive.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.helpalive.com/dashboard/docs-api
coverage:
  checked: '2026-12-21'
  detail: Docs site provides only HTML/markdown without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.helpalive.com/dashboard/docs-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: HelpAlive provides an AI‑powered in‑app customer support agent that helps SaaS users by planning and executing steps when they encounter issues. The platform integrates with applications to offer contextual assistance, automate troubleshooting, and improve user experience through conversational AI and workflow automation.
image: https://cdn.prod.website-files.com/69e15476d5cc380372ebe2c3/6b0efc2669dc01abde49e2ef_helpalive-og-home-20261201-v2.png
json_schemas:
- name: PostAiContentImportSourcesRequest
  property_count: 2
  slug: helpalive-com-post-ai-content-import-sources-request
- name: PostAiExternalPagesRequest
  property_count: 8
  slug: helpalive-com-post-ai-external-pages-request
- name: PostApiDocsV1AiContentImportSourcesRequest
  property_count: 2
  slug: helpalive-com-post-api-docs-v1-ai-content-import-sources-request
- name: PostApiDocsV1AiExternalPagesRequest
  property_count: 6
  slug: helpalive-com-post-api-docs-v1-ai-external-pages-request
- name: PutAiContentImportSourcesIdRequest
  property_count: 2
  slug: helpalive-com-put-ai-content-import-sources-id-request
- name: PutAiExternalPagesIdRequest
  property_count: 6
  slug: helpalive-com-put-ai-external-pages-id-request
jsonld:
- class_count: 6
  name: Helpalive Com Context
  property_count: 10
  slug: helpalive-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.helpalive.com.
  name: HelpAlive MCP Server
  slug: helpalive-com-mcp-yml
modified: '2026-12-21'
name: HelpAlive
nav: Providers
network: true
overview: 'HelpAlive is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Support, Onboarding, Customer Success, and AI Agents.


  The HelpAlive catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HelpAlive''s developer surface includes changelog, support, signup flow, pricing, getting-started guide, documentation, and 18 more developer resources.'
plans:
- name: HelpAlive Plans Pricing
  plan_count: 4
  slug: helpalive-com-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: HelpAlive API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: helpalive-com-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 36.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.32
  coverage:
    artifact_dirs: 20
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 31.9
    discoverability: 58.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: HelpAlive Domain Security
  slug: helpalive-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: helpalive-com
tags:
- Support
- Onboarding
- Customer Success
- AI Agents
website: https://helpalive.com
---
