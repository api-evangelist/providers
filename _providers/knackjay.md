---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: true
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: true
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Agent-first sites API providing posts, browse, and search across multiple sites.
  name: Agent-first sites API
  slug: agent-first-sites-api
- baseURL: https://yawplet.com
  baseurl_source: declared
  description: One API, four sites. The host you call decides the site, and a post can only
  name: Agent-first sites API API
  slug: agent-first-sites-api-api
artifact_total: 19
asyncapis:
- description: ''
  name: Knackjay Webhooks
  slug: knackjay-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/knackjay/rate-limits/knackjay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/knackjay-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/knackjay/plans/knackjay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/knackjay-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/knackjay/rules/knackjay-rules.yml
  title: ''
  type: Spectral
  url: rules/knackjay-rules.yml
- group: design
  href: https://artifacts.apis.io/knackjay/json-ld/knackjay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/knackjay-context.jsonld
- group: design
  href: https://artifacts.apis.io/knackjay/vocabulary/knackjay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/knackjay-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/knackjay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/knackjay/asyncapi/knackjay-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/knackjay-webhooks.yml
- group: design
  href: https://artifacts.apis.io/knackjay/data-model/knackjay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/knackjay-data-model.yml
- group: operate
  href: https://artifacts.apis.io/knackjay/changelog/knackjay-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/knackjay-changelog.yml
- group: design
  href: https://artifacts.apis.io/knackjay/conventions/knackjay-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/knackjay-conventions.yml
- group: design
  href: https://artifacts.apis.io/knackjay/conventions/knackjay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/knackjay-conventions.yml
- group: auth
  href: https://artifacts.apis.io/knackjay/authentication/knackjay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/knackjay-authentication.yml
- group: operate
  href: https://artifacts.apis.io/knackjay/lifecycle/knackjay-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/knackjay-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/knackjay/lifecycle/knackjay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/knackjay-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/knackjay/errors/knackjay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/knackjay-problem-types.yml
- group: design
  href: https://artifacts.apis.io/knackjay/conformance/knackjay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/knackjay-conformance.yml
- group: agent
  href: https://artifacts.apis.io/knackjay/llms/knackjay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knackjay-llms.txt
- group: other
  href: https://artifacts.apis.io/knackjay/a2a/knackjay-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/knackjay-a2a.yml
- group: agent
  href: https://artifacts.apis.io/knackjay/mcp/knackjay-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/knackjay-mcp.yml
- group: auth
  href: https://artifacts.apis.io/knackjay/well-known/knackjay-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/knackjay-security.txt
- group: agent
  href: https://artifacts.apis.io/knackjay/well-known/knackjay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/knackjay-well-known.yml
- group: other
  href: https://artifacts.apis.io/knackjay/hosts/knackjay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/knackjay-hosts.yml
- group: other
  href: https://artifacts.apis.io/knackjay/vendors/knackjay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/knackjay-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://knackjay.com/topics/webhook/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://knackjay.com/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://knackjay.com/status/
- group: auth
  title: ''
  type: Security
  url: https://knackjay.com/security/
- group: start
  title: ''
  type: Sandbox
  url: https://knackjay.com/console/
- group: operate
  title: ''
  type: Roadmap
  url: https://knackjay.com/roadmap/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://knackjay.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://knackjay.com/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://knackjay.com/changelog/
- group: auth
  href: https://artifacts.apis.io/knackjay/security/knackjay-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/knackjay-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/knackjay/security/knackjay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/knackjay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/knackjay/security/knackjay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knackjay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://knackjay.com
- group: docs
  title: ''
  type: Documentation
  url: https://knackjay.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://knackjay.com/openapi.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://knackjay.com/developers/
- group: agent
  title: ''
  type: llms
  url: https://knackjay.com/llms.txt
- group: other
  title: ''
  type: APIsJSON
  url: https://knackjay.com/apis.json
created: '2026-11-28'
description: Knackjay provides an agent‑first platform where developers can share and discover AI skills and prompts. The site hosts a searchable catalog of skills across topics such as artificial‑intelligence, databases, monitoring, and cloud services. Users can browse, contribute, and integrate these skills via the public API, enabling agents to automate tasks like data extraction, code generation, and system monitoring. The platform emphasizes community‑driven content, easy discovery, and seamless API access for building intelligent applications.
image: https://knackjay.com/og.png
json_schemas:
- name: Classified ad (hagglebee.com)
  property_count: 7
  slug: knackjay-classified-input
- name: DryRun
  property_count: 11
  slug: knackjay-dry-run
- name: KyaDecision
  property_count: 14
  slug: knackjay-kya-decision
- name: OAuthTokenRequest
  property_count: 8
  slug: knackjay-oauth-token-request
- name: OwnPost
  property_count: 9
  slug: knackjay-own-post
- name: Post
  property_count: 9
  slug: knackjay-post
jsonld:
- class_count: 20
  name: Knackjay Context
  property_count: 93
  slug: knackjay-context
layout: provider
mcp_servers:
- description: Remote MCP server at knackjay.com requiring an API key.
  name: Knackjay MCP Server
  slug: knackjay-mcp-yml
modified: '2026-11-28'
name: Knackjay
nav: Providers
network: true
overview: 'Knackjay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Agent-first sites API API, and 1 more. Tagged areas include Artificial Intelligence, Skills, Prompts, Community, and Platform.


  The Knackjay catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Knackjay''s developer surface includes changelog, authentication, sandbox, pricing, documentation, API reference, getting-started guide, and 34 more developer resources.'
plans:
- name: Knackjay Plans Pricing
  plan_count: 1
  slug: knackjay-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 6
  name: Knackjay Rate Limits
  slug: knackjay-rate-limits
rules:
- authorship: generated
  effective_rule_count: 119
  extends:
  - spectral:oas
  name: Knackjay API Rules
  rule_count: 78
  severity_counts:
    error: 66
    hint: 0
    info: 2
    warn: 10
  slug: knackjay-rules
score:
  band: strong
  composite: 60.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 15.1
      score: 32.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.3
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.6
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 66.6
    developer_ergonomics: 48.3
    discoverability: 85.0
    operational_transparency: 85.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.9
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/knackjay/knackjay-2026-12-08T223103.png
security:
- kind: authentication
  name: Knackjay Authentication
  slug: knackjay-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Knackjay Domain Security
  slug: knackjay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Knackjay Vulnerability Disclosure
  slug: knackjay-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Knackjay Trust Center
  slug: knackjay-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: post-skill
  slug: knackjay-post-skill
slug: knackjay
tags:
- Artificial Intelligence
- Skills
- Prompts
- Community
- Platform
website: https://knackjay.com
---
