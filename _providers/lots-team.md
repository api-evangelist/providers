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
    dry_run_mode: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 43
  human_in_the_loop: 0
  name: LotsTeam Agentic Access
  operation_count: 72
  slug: lots-team-agentic-access
  summary_line: 72 operations · 43 acting
api_count: 1
apis:
- baseURL: https://api.lots.team
  baseurl_source: declared
  description: REST API for a LotsTeam workspace operated by LotsTech - collect feature requests and feedback posts, run the support inbox and reply to customers, manage tasks and comments, publish changelog updates
  name: LotsTeam API
  slug: lots-team-api
- description: 'Remote MCP server (Streamable HTTP) giving ChatGPT, Claude and other MCP clients the LotsTeam workspace tools - posts, tasks, support cases, changelog, team and project administration. OAuth 2.1 with '
  name: LotsTeam MCP Server
  slug: lots-team-mcp
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/lots-team/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/lots-team/agentic-access/lots-team-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lots-team-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lots-team/errors/lots-team-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lots-team-problem-types.yml
- group: build
  href: https://artifacts.apis.io/lots-team/integrations/lots-team-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lots-team-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/lots-team/scopes/lots-team-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lots-team-scopes.yml
- group: other
  href: https://artifacts.apis.io/lots-team/capabilities/lots-team-capability-edges.yml
  title: LotsTeam Business Capability Map
  type: CapabilityMap
  url: capabilities/lots-team-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/lots-team/well-known/lots-team-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-team-www-security.txt
- group: commercial
  href: https://artifacts.apis.io/lots-team/plans/lots-team-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lots-team-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lots-team/rules/lots-team-rules.yml
  title: ''
  type: Spectral
  url: rules/lots-team-rules.yml
- group: design
  href: https://artifacts.apis.io/lots-team/json-ld/lots-team-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lots-team-context.jsonld
- group: design
  href: https://artifacts.apis.io/lots-team/vocabulary/lots-team-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lots-team-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lots-team/data-model/lots-team-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lots-team-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lotstech.com/security
- group: auth
  href: https://artifacts.apis.io/lots-team/authentication/lots-team-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lots-team-authentication.yml
- group: design
  href: https://artifacts.apis.io/lots-team/conformance/lots-team-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lots-team-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lots-team/llms/lots-team-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lots-team-llms.txt
- group: auth
  href: https://artifacts.apis.io/lots-team/well-known/lots-team-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-team-security.txt
- group: agent
  href: https://artifacts.apis.io/lots-team/well-known/lots-team-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lots-team-well-known.yml
- group: other
  href: https://artifacts.apis.io/lots-team/hosts/lots-team-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lots-team-hosts.yml
- group: other
  href: https://artifacts.apis.io/lots-team/vendors/lots-team-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lots-team-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://lots.team/help
- group: operate
  title: ''
  type: ChangeLog
  url: https://lots.team/features/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.lots.team
- group: commercial
  title: ''
  type: Pricing
  url: https://lots.team/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://lots.team/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://api.lots.team/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.lots.team/docs.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lotstech.com/terms-of-service
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.lots.team/docs
- group: auth
  href: https://artifacts.apis.io/lots-team/security/lots-team-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lots-team-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lots-team/security/lots-team-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lots-team-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lots.team/
created: '2026-11-17'
description: LotsTeam is an AI‑powered product‑ops platform that lets founders and small product teams collect feature requests, support messages and user feedback directly from their website. The tool turns these inputs into tasks, lets teams prioritize, and automatically publishes shipped updates. It integrates with ChatGPT, Claude and other AI agents, offering a seamless workflow without needing separate API keys. Pricing starts at $9 per project per month, with higher tiers for multiple projects and advanced features.
image: https://lots.team/og-image.png
json_schemas:
- name: GetApiV1LotsteamEndpointResponse
  property_count: 3
  slug: lots-team-get-api-v1-lotsteam-endpoint-response
- name: PostApiV1LotsteamChangelogRequest
  property_count: 3
  slug: lots-team-post-api-v1-lotsteam-changelog-request
- name: PostApiV1LotsteamFeedbackRequest
  property_count: 10
  slug: lots-team-post-api-v1-lotsteam-feedback-request
- name: PostApiV1LotsteamSupportProjectsProjectidRequestsRequest
  property_count: 7
  slug: lots-team-post-api-v1-lotsteam-support-projects-projectid-requests-request
jsonld:
- class_count: 1
  name: Lots Team Context
  property_count: 2
  slug: lots-team-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.lots.team over streamable HTTP requiring OAuth; 75 tools listed.
  name: LotsTeam MCP Server
  slug: lotsteam-mcp-server
modified: '2026-12-18'
name: LotsTeam
nav: Providers
network: true
overview: 'LotsTeam publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Product Ops, Artificial Intelligence, Feedback, Software-as-a-Service, and Startups.


  The LotsTeam catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LotsTeam''s developer surface includes authentication, support, changelog, engineering blog, pricing, getting-started guide, documentation, and 25 more developer resources.'
plans:
- name: LotsTeam Plans Pricing
  plan_count: 4
  slug: lots-team-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: LotsTeam API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: lots-team-rules
scopes:
- name: LotsTeam Scopes
  scope_count: 6
  slug: lots-team-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.1
      facet: regulatory
      mean: 15.1
      score: 35.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.07
  coverage:
    artifact_dirs: 28
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 44.8
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 50.0
      derived: 1
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lots-team/lots-team-2026-12-08T225354.png
security:
- kind: authentication
  name: LotsTeam Authentication
  slug: lots-team-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LotsTeam Domain Security
  slug: lots-team-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LotsTeam Vulnerability Disclosure
  slug: lots-team-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: ship-feedback-to-changelog
  slug: lots-team-ship-feedback-to-changelog
  url: https://artifacts.apis.io/lots-team/skills/lots-team-ship-feedback-to-changelog.md
- name: lots-team
  slug: lots-team-skill
  url: https://artifacts.apis.io/lots-team/skills/lots-team-skill.md
slug: lots-team
tags:
- Product Ops
- Artificial Intelligence
- Feedback
- Software-as-a-Service
- Startups
website: https://lots.team/
---
