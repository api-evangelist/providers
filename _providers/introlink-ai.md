---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 2
  name: IntroLink Agentic Access
  operation_count: 94
  slug: introlink-ai-agentic-access
  summary_line: 94 operations · 53 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.introlink.ai/v1
  baseurl_source: declared
  description: Intro asks drafted into your Gmail drafts and followed after, and the intro requests founders send you. Nothing here sends email.
  name: IntroLink Asks API
  slug: introlink-ai-asks-api
- baseURL: https://app.introlink.ai/v1
  baseurl_source: declared
  description: 'Emails to the people nobody can introduce you to: draft a campaign from a list, start it once you have read it, and follow its replies and meetings. Starting or resuming one sends real email from your'
  name: IntroLink Campaigns API
  slug: introlink-ai-campaigns-api
- baseURL: https://app.introlink.ai/v1
  baseurl_source: declared
  description: Who your side knows at a company and every path into it, the companies you watch, and which are your customers.
  name: IntroLink Companies API
  slug: introlink-ai-companies-api
- baseURL: https://app.introlink.ai/v1
  baseurl_source: declared
  description: 'Your roster of connectors: who is on it, in which group, and who the Add connectors picker suggests.'
  name: IntroLink Connectors API
  slug: introlink-ai-connectors-api
- baseURL: https://app.introlink.ai/v1
  baseurl_source: declared
  description: 'People graphs: ready-made graphs of whole industries, how many of their people you reach, each graph''s people and firms filtered with your best way in, and saving them as targets or a list.'
  name: IntroLink Graphs API
  slug: introlink-ai-graphs-api
- baseURL: https://app.introlink.ai/v1
  baseurl_source: declared
  description: 'Import people into your network, or a connector''s, and see how far an import got: a people import or a target import.'
  name: IntroLink Import API
  slug: introlink-ai-import-api
- baseURL: https://app.introlink.ai/v1
  baseurl_source: declared
  description: 'Your lists of people and of companies: make, rename and delete them, and add, take off and put back who is on them.'
  name: IntroLink Lists API
  slug: introlink-ai-lists-api
- baseURL: https://app.introlink.ai/v1
  baseurl_source: declared
  description: Search your network, look up one person and every path to them, and make the People page's bulk edits.
  name: IntroLink People API
  slug: introlink-ai-people-api
- baseURL: https://app.introlink.ai/v1
  baseurl_source: declared
  description: Who and which companies you can reach through one person, who a connector is closest to, and your whole graph, filtered.
  name: IntroLink Reach API
  slug: introlink-ai-reach-api
- baseURL: https://app.introlink.ai/v1
  baseurl_source: declared
  description: 'Tell IntroLink who knows whom, and why: rooms of people who were on a team, a deal or a board together, and taking them away again.'
  name: IntroLink Relationships API
  slug: introlink-ai-relationships-api
- baseURL: https://app.introlink.ai/v1
  baseurl_source: declared
  description: Job moves, alumni and relationships going quiet, and marking them dismissed or seen.
  name: IntroLink Signals API
  slug: introlink-ai-signals-api
- baseURL: https://app.introlink.ai/v1
  baseurl_source: declared
  description: 'The people you want to meet and their firms: add them one call at a time or import thousands from Apollo or Clay, rank the firms by your best warm path to each, and see each firm''s people.'
  name: IntroLink Targets API
  slug: introlink-ai-targets-api
- baseURL: https://app.introlink.ai/v1
  baseurl_source: declared
  description: Your plan and what's left this month, what your workspace used and was charged, and what each thing costs.
  name: IntroLink Usage API
  slug: introlink-ai-usage-api
- baseURL: https://app.introlink.ai/v1
  baseurl_source: declared
  description: Events IntroLink sends to your own address, signed the Standard Webhooks way.
  name: IntroLink Webhooks API
  slug: introlink-ai-webhooks-api
artifact_total: 32
asyncapis:
- description: ''
  name: Introlink Ai Webhooks
  slug: introlink-ai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/introlink-ai/agentic-access/introlink-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/introlink-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/introlink-ai/plans/introlink-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/introlink-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/introlink-ai/rules/introlink-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/introlink-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/introlink-ai/json-ld/introlink-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/introlink-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/introlink-ai/vocabulary/introlink-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/introlink-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/introlink-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/introlink-ai/asyncapi/introlink-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/introlink-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/introlink-ai/data-model/introlink-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/introlink-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/introlink-ai/changelog/introlink-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/introlink-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/introlink-ai/errors/introlink-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/introlink-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/introlink-ai/conformance/introlink-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/introlink-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/introlink-ai/llms/introlink-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/introlink-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/introlink-ai/a2a/introlink-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/introlink-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/introlink-ai/mcp/introlink-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/introlink-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/introlink-ai/well-known/introlink-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/introlink-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/introlink-ai/hosts/introlink-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/introlink-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/introlink-ai/vendors/introlink-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/introlink-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://introlink.ai/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://introlink.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://introlink.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://introlink.ai/privacy
- group: other
  title: ''
  type: Leadership
  url: https://introlink.ai/company-graph/team
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.introlink.ai/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://introlink.ai/changelog
- group: auth
  href: https://artifacts.apis.io/introlink-ai/authentication/introlink-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/introlink-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/introlink-ai/security/introlink-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/introlink-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://introlink.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.introlink.ai/public-api/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://introlink.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://introlink.ai/blog
created: '2026-12-16'
description: IntroLink provides a warm-introduction platform that maps professional networks to help users find and request introductions. Users connect accounts like LinkedIn, Gmail, and HubSpot, then the service suggests warm paths and drafts outreach messages. It supports AI assistants such as Claude and ChatGPT for automated queries. The platform offers free coverage for up to 200 companies and paid plans for larger usage. It aims to reduce cold outreach friction for founders, sales teams, and investors.
image: https://introlink.ai/social-card.png
json_schemas:
- name: Campaign
  property_count: 18
  slug: introlink-ai-campaign
- name: Pricing
  property_count: 9
  slug: introlink-ai-pricing
- name: TargetImport
  property_count: 22
  slug: introlink-ai-target-import
- name: TargetMappingRun
  property_count: 18
  slug: introlink-ai-target-mapping-run
- name: UsageCredits
  property_count: 17
  slug: introlink-ai-usage-credits
- name: Usage
  property_count: 9
  slug: introlink-ai-usage
jsonld:
- class_count: 120
  name: Introlink Ai Context
  property_count: 309
  slug: introlink-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.introlink.ai requiring an API key.
  name: IntroLink MCP Server
  slug: introlink-ai-mcp-yml
modified: '2026-12-16'
name: IntroLink
nav: Providers
network: true
overview: 'IntroLink publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Asks API, Campaigns API, Companies API, and 11 more. Tagged areas include Company, Warm Introductions, AI Assistant, Sales Enablement, and Networking.


  The IntroLink catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  IntroLink''s developer surface includes changelog, getting-started guide, authentication, documentation, pricing, engineering blog, and 24 more developer resources.'
plans:
- name: IntroLink Plans Pricing
  plan_count: 6
  slug: introlink-ai-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: IntroLink API Rules
  rule_count: 63
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 9
  slug: introlink-ai-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 17.9
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 52.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.4
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 75.9
    developer_ergonomics: 36.6
    discoverability: 76.7
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: IntroLink Authentication
  slug: introlink-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: IntroLink Domain Security
  slug: introlink-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: introlink-ai-add-and-list-connectors
  slug: introlink-ai-add-and-list-connectors
  url: https://artifacts.apis.io/introlink-ai/skills/introlink-ai-add-and-list-connectors.md
- name: introlink-ai-add-person-note
  slug: introlink-ai-add-person-note
  url: https://artifacts.apis.io/introlink-ai/skills/introlink-ai-add-person-note.md
- name: introlink-ai-manage-relationships
  slug: introlink-ai-manage-relationships
  url: https://artifacts.apis.io/introlink-ai/skills/introlink-ai-manage-relationships.md
- name: introlink-ai-watch-companies
  slug: introlink-ai-watch-companies
  url: https://artifacts.apis.io/introlink-ai/skills/introlink-ai-watch-companies.md
slug: introlink-ai
tags:
- Company
- Warm Introductions
- AI Assistant
- Sales Enablement
- Networking
website: https://introlink.ai
---
