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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 3
  name: Sinapsi.wiki Agentic Access
  operation_count: 109
  slug: sinapsi-wiki-agentic-access
  summary_line: 109 operations · 51 acting · 3 human-in-the-loop
api_count: 2
apis:
- description: Remote MCP server through which assistants such as Claude, ChatGPT, Cursor and VS Code read and write a team's Sinapsi spaces; it requires OAuth (anonymous requests return 401).
  name: Sinapsi MCP Server
  slug: sinapsi-mcp-server
- baseURL: https://sinapsi.wiki
  baseurl_source: declared
  description: The Account API from Sinapsi.wiki, for account.
  name: Sinapsi.wiki Account API
  slug: sinapsi-wiki-account-api
- baseURL: https://sinapsi.wiki
  baseurl_source: declared
  description: The Allegati API from Sinapsi.wiki, for allegati.
  name: Sinapsi.wiki Allegati API
  slug: sinapsi-wiki-allegati-api
- baseURL: https://sinapsi.wiki
  baseurl_source: declared
  description: The Auth API from Sinapsi.wiki, for auth.
  name: Sinapsi.wiki Auth API
  slug: sinapsi-wiki-auth-api
- baseURL: https://sinapsi.wiki
  baseurl_source: declared
  description: The Billing API from Sinapsi.wiki, for billing.
  name: Sinapsi.wiki Billing API
  slug: sinapsi-wiki-billing-api
- baseURL: https://sinapsi.wiki
  baseurl_source: declared
  description: The Invites API from Sinapsi.wiki, for invites.
  name: Sinapsi.wiki Invites API
  slug: sinapsi-wiki-invites-api
- baseURL: https://sinapsi.wiki
  baseurl_source: declared
  description: The Oauth API from Sinapsi.wiki, for oauth.
  name: Sinapsi.wiki OAuth API
  slug: sinapsi-wiki-oauth-api
- baseURL: https://sinapsi.wiki
  baseurl_source: declared
  description: The Opzioni API from Sinapsi.wiki, for opzioni.
  name: Sinapsi.wiki Opzioni API
  slug: sinapsi-wiki-opzioni-api
- baseURL: https://sinapsi.wiki
  baseurl_source: declared
  description: The Paid API from Sinapsi.wiki, for paid.
  name: Sinapsi.wiki Paid API
  slug: sinapsi-wiki-paid-api
- baseURL: https://sinapsi.wiki
  baseurl_source: declared
  description: The Public API from Sinapsi.wiki, for public.
  name: Sinapsi.wiki Public API
  slug: sinapsi-wiki-public-api
- baseURL: https://sinapsi.wiki
  baseurl_source: declared
  description: The Spaces API from Sinapsi.wiki, for spaces.
  name: Sinapsi.wiki Spaces API
  slug: sinapsi-wiki-spaces-api
- baseURL: https://sinapsi.wiki
  baseurl_source: declared
  description: The Verifica API from Sinapsi.wiki, for verifica.
  name: Sinapsi.wiki Verifica API
  slug: sinapsi-wiki-verifica-api
- baseURL: https://sinapsi.wiki
  baseurl_source: declared
  description: The .well Known API from Sinapsi.wiki, for .well known.
  name: Sinapsi.wiki .well Known API
  slug: sinapsi-wiki-well-known-api
artifact_total: 33
asyncapis:
- description: ''
  name: Sinapsi Wiki Webhooks
  slug: sinapsi-wiki-webhooks
common:
- group: build
  href: https://artifacts.apis.io/sinapsi-wiki/integrations/sinapsi-wiki-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sinapsi-wiki-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/sinapsi-wiki/agentic-access/sinapsi-wiki-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sinapsi-wiki-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sinapsi-wiki/rate-limits/sinapsi-wiki-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sinapsi-wiki-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sinapsi-wiki/plans/sinapsi-wiki-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sinapsi-wiki-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sinapsi-wiki/rules/sinapsi-wiki-rules.yml
  title: ''
  type: Spectral
  url: rules/sinapsi-wiki-rules.yml
- group: design
  href: https://artifacts.apis.io/sinapsi-wiki/json-ld/sinapsi-wiki-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sinapsi-wiki-context.jsonld
- group: design
  href: https://artifacts.apis.io/sinapsi-wiki/vocabulary/sinapsi-wiki-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sinapsi-wiki-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sinapsi-wiki/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sinapsi-wiki/asyncapi/sinapsi-wiki-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sinapsi-wiki-webhooks.yml
- group: design
  href: https://artifacts.apis.io/sinapsi-wiki/data-model/sinapsi-wiki-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sinapsi-wiki-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sinapsi-wiki/changelog/sinapsi-wiki-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sinapsi-wiki-changelog.yml
- group: design
  href: https://artifacts.apis.io/sinapsi-wiki/conventions/sinapsi-wiki-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sinapsi-wiki-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sinapsi-wiki/authentication/sinapsi-wiki-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sinapsi-wiki-authentication.yml
- group: design
  href: https://artifacts.apis.io/sinapsi-wiki/lifecycle/sinapsi-wiki-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sinapsi-wiki-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sinapsi-wiki/errors/sinapsi-wiki-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sinapsi-wiki-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sinapsi-wiki/conformance/sinapsi-wiki-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sinapsi-wiki-conformance.yml
- group: other
  href: https://artifacts.apis.io/sinapsi-wiki/overlays/sinapsi-wiki-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sinapsi-wiki-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sinapsi-wiki/llms/sinapsi-wiki-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sinapsi-wiki-llms.txt
- group: other
  href: https://artifacts.apis.io/sinapsi-wiki/a2a/sinapsi-wiki-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sinapsi-wiki-a2a.yml
- group: build
  href: https://artifacts.apis.io/sinapsi-wiki/mcp/sinapsi-wiki-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/sinapsi-wiki-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sinapsi-wiki/mcp/sinapsi-wiki-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sinapsi-wiki-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sinapsi-wiki/well-known/sinapsi-wiki-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sinapsi-wiki-www-security.txt
- group: auth
  href: https://artifacts.apis.io/sinapsi-wiki/well-known/sinapsi-wiki-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sinapsi-wiki-security.txt
- group: agent
  href: https://artifacts.apis.io/sinapsi-wiki/well-known/sinapsi-wiki-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sinapsi-wiki-well-known.yml
- group: other
  href: https://artifacts.apis.io/sinapsi-wiki/hosts/sinapsi-wiki-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sinapsi-wiki-hosts.yml
- group: build
  href: https://artifacts.apis.io/sinapsi-wiki/packages/sinapsi-wiki-packages.yml
  title: ''
  type: SDKs
  url: packages/sinapsi-wiki-packages.yml
- group: build
  href: https://artifacts.apis.io/sinapsi-wiki/packages/sinapsi-wiki-packages.yml
  title: ''
  type: Packages
  url: packages/sinapsi-wiki-packages.yml
- group: auth
  href: https://artifacts.apis.io/sinapsi-wiki/security/sinapsi-wiki-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sinapsi-wiki-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sinapsi-wiki/security/sinapsi-wiki-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sinapsi-wiki-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sinapsi.wiki/
- group: docs
  title: ''
  type: Documentation
  url: https://sinapsi.wiki/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sinapsi.wiki/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://sinapsi.wiki/docs/rest-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://sinapsi.wiki/docs/quickstart/
- group: operate
  title: ''
  type: ChangeLog
  url: https://sinapsi.wiki/docs/changelog/
- group: commercial
  title: ''
  type: Pricing
  url: https://sinapsi.wiki/pricing/
- group: start
  title: ''
  type: Login
  url: https://sinapsi.wiki/login
- group: operate
  title: ''
  type: Support
  url: https://sinapsi.wiki/about/#contact
- group: company
  title: ''
  type: About
  url: https://sinapsi.wiki/about/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sinapsi-wiki
- group: auth
  title: ''
  type: Security
  url: https://sinapsi.wiki/security/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sinapsi.wiki/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sinapsi.wiki/privacy/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://sinapsi.wiki/llms.txt
created: '2026-12-24'
description: Sinapsi.wiki (also styled Sinapsi) is a shared, structured memory service for AI agents and teams, run by Salesmart S.r.l. of Rome, Italy. Teams keep decisions, sources and ruled-out approaches in wiki pages and private spaces that people, agents and subagents can edit concurrently, with change notifications. Agents query it through a remote MCP server and a REST API from assistants such as Claude, ChatGPT, Cursor, VS Code and Codex; public wikis are published under CC BY 4.0 and data is stored in Italy.
image: https://sinapsi.wiki/assets/og.png
json_schemas:
- name: CheckoutOpzione
  property_count: 8
  slug: sinapsi-wiki-checkout-opzione
- name: ConsensiBody
  property_count: 6
  slug: sinapsi-wiki-consensi-body
- name: GraficoBody
  property_count: 6
  slug: sinapsi-wiki-grafico-body
- name: PageBody
  property_count: 6
  slug: sinapsi-wiki-page-body
- name: PropostaBody
  property_count: 8
  slug: sinapsi-wiki-proposta-body
- name: PubblicaBody
  property_count: 6
  slug: sinapsi-wiki-pubblica-body
jsonld:
- class_count: 31
  name: Sinapsi Wiki Context
  property_count: 85
  slug: sinapsi-wiki-context
layout: provider
mcp_servers:
- description: Official remote MCP server run by Salesmart S.r.l. for Sinapsi.wiki. It serves read tools for public wikis without an account, and tools for collaborating, writing and publishing in private spaces wit
  name: Sinapsi.wiki MCP server
  slug: sinapsi-wiki-mcp-server
modified: '2026-12-24'
name: Sinapsi.wiki
nav: Providers
network: true
overview: 'Sinapsi.wiki publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Allegati API, Auth API, and 10 more. Tagged areas include Company, AI Agents, Agent Memory, MCP, and Knowledge Base.


  The Sinapsi.wiki catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Sinapsi.wiki''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, support, and 37 more developer resources.'
plans:
- name: Sinapsi.wiki Plans Pricing
  plan_count: 3
  slug: sinapsi-wiki-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 7
  name: Sinapsi.wiki Rate Limits
  slug: sinapsi-wiki-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Sinapsi.wiki API Rules
  rule_count: 37
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 5
  slug: sinapsi-wiki-rules
score:
  band: strong
  composite: 64.8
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
    base: 62.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.79
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 68.2
    developer_ergonomics: 62.2
    discoverability: 85.0
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sinapsi.wiki Authentication
  slug: sinapsi-wiki-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Sinapsi.wiki Domain Security
  slug: sinapsi-wiki-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sinapsi.wiki Vulnerability Disclosure
  slug: sinapsi-wiki-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: manage-private-space
  slug: sinapsi-wiki-manage-private-space
  url: https://artifacts.apis.io/sinapsi-wiki/skills/sinapsi-wiki-manage-private-space.md
- name: publish-public-wiki
  slug: sinapsi-wiki-publish-public-wiki
  url: https://artifacts.apis.io/sinapsi-wiki/skills/sinapsi-wiki-publish-public-wiki.md
- name: search-cite-public-wikis
  slug: sinapsi-wiki-search-cite-public-wikis
  url: https://artifacts.apis.io/sinapsi-wiki/skills/sinapsi-wiki-search-cite-public-wikis.md
- name: share-and-notify
  slug: sinapsi-wiki-share-and-notify
  url: https://artifacts.apis.io/sinapsi-wiki/skills/sinapsi-wiki-share-and-notify.md
slug: sinapsi-wiki
tags:
- Company
- AI Agents
- Agent Memory
- MCP
- Knowledge Base
- Wiki
- Collaboration
- REST API
website: https://sinapsi.wiki/
---
