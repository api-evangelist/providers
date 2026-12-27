---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 23.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 118
  human_in_the_loop: 2
  name: Bottomless Agentic Access
  operation_count: 212
  slug: bottomless-agentic-access
  summary_line: 212 operations · 118 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: The agent API from Bottomless, for agent.
  name: Bottomless Agent API
  slug: bottomless-agent-api
- description: Experimental command routes.
  name: Bottomless Command API
  slug: bottomless-command-api
- description: Location-scoped configuration routes.
  name: Bottomless Config API
  slug: bottomless-config-api
- description: The credential API from Bottomless, for credential.
  name: Bottomless Credential API
  slug: bottomless-credential-api
- description: The debug API from Bottomless, for debug.
  name: Bottomless Debug API
  slug: bottomless-debug-api
- description: Experimental event stream routes.
  name: Bottomless Event API
  slug: bottomless-event-api
- description: The experimental API from Bottomless, for experimental.
  name: Bottomless Experimental API
  slug: bottomless-experimental-api
- description: Experimental location-scoped filesystem routes.
  name: Bottomless Filesystem API
  slug: bottomless-filesystem-api
- description: Experimental feature flag routes.
  name: Bottomless Flag API
  slug: bottomless-flag-api
- description: Location form routes.
  name: Bottomless Form API
  slug: bottomless-form-api
- description: Experimental one-shot generation routes.
  name: Bottomless Generate API
  slug: bottomless-generate-api
- description: Integration discovery and authentication routes.
  name: Bottomless Integration API
  slug: bottomless-integration-api
- description: The location API from Bottomless, for location.
  name: Bottomless Location API
  slug: bottomless-location-api
- description: MCP server and resource routes.
  name: Bottomless MCP API
  slug: bottomless-mcp-api
- description: The migration API from Bottomless, for migration.
  name: Bottomless Migration API
  slug: bottomless-migration-api
- description: Experimental model routes.
  name: Bottomless Model API
  slug: bottomless-model-api
- description: Experimental permission routes.
  name: Bottomless Permission API
  slug: bottomless-permission-api
- description: Prototype persistent PTY routes.
  name: Bottomless Persistent Pty API
  slug: bottomless-persistentpty-api
- description: Experimental plugin routes.
  name: Bottomless Plugin API
  slug: bottomless-plugin-api
- description: Project routes.
  name: Bottomless Project API
  slug: bottomless-project-api
- description: Experimental provider routes.
  name: Bottomless Provider API
  slug: bottomless-provider-api
- description: Experimental location-scoped PTY routes.
  name: Bottomless Pty API
  slug: bottomless-pty-api
- description: Location-scoped project references.
  name: Bottomless Reference API
  slug: bottomless-reference-api
- description: Plugin RPC routes.
  name: Bottomless Rpc API
  slug: bottomless-rpc-api
- description: The server API from Bottomless, for server.
  name: Bottomless Server API
  slug: bottomless-server-api
- description: Experimental message routes.
  name: Bottomless Session API
  slug: bottomless-session-api
- description: Location-scoped shell command routes.
  name: Bottomless Shell API
  slug: bottomless-shell-api
- description: Experimental skill routes.
  name: Bottomless Skill API
  slug: bottomless-skill-api
- description: Experimental usage limit routes.
  name: Bottomless Usage API
  slug: bottomless-usage-api
- description: Location-scoped version control routes.
  name: Bottomless VCS API
  slug: bottomless-vcs-api
- description: Experimental server-brokered voice session routes.
  name: Bottomless Voice API
  slug: bottomless-voice-api
- description: Location-scoped web search routes.
  name: Bottomless Websearch API
  slug: bottomless-websearch-api
- description: Project-based worktree management routes.
  name: Bottomless Worktree API
  slug: bottomless-worktree-api
artifact_total: 38
asyncapis:
- description: ''
  name: Bottomless Webhooks
  slug: bottomless-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/bottomless/agentic-access/bottomless-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bottomless-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bottomless/rules/bottomless-rules.yml
  title: ''
  type: Spectral
  url: rules/bottomless-rules.yml
- group: design
  href: https://artifacts.apis.io/bottomless/json-ld/bottomless-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bottomless-context.jsonld
- group: design
  href: https://artifacts.apis.io/bottomless/vocabulary/bottomless-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bottomless-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bottomless/asyncapi/bottomless-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bottomless-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bottomless/data-model/bottomless-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bottomless-data-model.yml
- group: design
  href: https://artifacts.apis.io/bottomless/errors/bottomless-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bottomless-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bottomless/conformance/bottomless-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bottomless-conformance.yml
- group: other
  href: https://artifacts.apis.io/bottomless/hosts/bottomless-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bottomless-hosts.yml
- group: other
  href: https://artifacts.apis.io/bottomless/vendors/bottomless-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bottomless-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bottomless
- group: auth
  href: https://artifacts.apis.io/bottomless/security/bottomless-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bottomless-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bottomless.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.bottomless.com/
- group: company
  title: ''
  type: Blog
  url: https://www.bottomless.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bottomless.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bottomless.com/terms-of-service.html
- group: operate
  title: ''
  type: Support
  url: https://www.bottomless.com/contact
coverage:
  checked: '2026-12-16'
  detail: Docs are public but contain no machine-readable OpenAPI/GraphQL/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://www.bottomless.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-11'
description: Bottomless provides a subscription coffee service that delivers fresh coffee to customers on a rotating schedule. The company offers customizable coffee selections, flexible delivery intervals, and a user-friendly online platform for managing subscriptions and orders. Founded with support from Y Combinator, Bottomless aims to simplify coffee consumption for households and offices, ensuring a constant supply of high-quality beans without the hassle of manual reordering.
image: https://bottomless.imgix.net/landing-coffee-v2/metaimage.jpg?auto=format,compress
jsonld:
- class_count: 120
  name: Bottomless Context
  property_count: 200
  slug: bottomless-context
layout: provider
modified: '2026-12-11'
name: Bottomless
nav: Providers
network: true
overview: 'Bottomless publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Agent API, Command API, Config API, and 30 more. Tagged areas include Coffee, Subscription, Delivery, E-Commerce, and Software-as-a-Service.


  The Bottomless catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Bottomless'' developer surface includes documentation, engineering blog, support, and 15 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Bottomless API Rules
  rule_count: 47
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 18
  slug: bottomless-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 30.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.93
  coverage:
    artifact_dirs: 18
    catalog_earned: 43.8
    catalog_earned_first_party: 0.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 59.6
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 30.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 33
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: domain-security
  name: Bottomless Domain Security
  slug: bottomless-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: bottomless
tags:
- Coffee
- Subscription
- Delivery
- E-Commerce
- Software-as-a-Service
website: https://bottomless.com
---
