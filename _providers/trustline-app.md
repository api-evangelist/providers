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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Trustline Agentic Access
  operation_count: 24
  slug: trustline-app-agentic-access
  summary_line: 24 operations · 13 acting
api_count: 1
apis:
- baseURL: https://trustline.app/api/v1
  baseurl_source: declared
  description: Read the plan and sending status of the account behind the key.
  name: Trustline Account API
  slug: trustline-app-account-api
- baseURL: https://trustline.app/api/v1
  baseurl_source: declared
  description: Create, send, track, remind, void and download documents.
  name: Trustline Documents API
  slug: trustline-app-documents-api
- baseURL: https://trustline.app/api/v1
  baseurl_source: declared
  description: Every operation by name, the same set the MCP tools and the CLI run.
  name: Trustline Ops API
  slug: trustline-app-ops-api
- baseURL: https://trustline.app/api/v1
  baseurl_source: declared
  description: Start an account from an email address; a person approves by email.
  name: Trustline Sign Up API
  slug: trustline-app-sign-up-api
- baseURL: https://trustline.app/api/v1
  baseurl_source: declared
  description: Save a document as a reusable template and send from it.
  name: Trustline Templates API
  slug: trustline-app-templates-api
- baseURL: https://trustline.app/api/v1
  baseurl_source: declared
  description: Register endpoints that receive signed event deliveries.
  name: Trustline Webhooks API
  slug: trustline-app-webhooks-api
artifact_total: 18
asyncapis:
- description: ''
  name: Trustline App Webhooks
  slug: trustline-app-webhooks
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://trustline.app/docs/agents
- group: agent
  href: https://artifacts.apis.io/trustline-app/agentic-access/trustline-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trustline-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/trustline-app/plans/trustline-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trustline-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trustline-app/rules/trustline-app-rules.yml
  title: ''
  type: Spectral
  url: rules/trustline-app-rules.yml
- group: design
  href: https://artifacts.apis.io/trustline-app/json-ld/trustline-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trustline-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/trustline-app/vocabulary/trustline-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trustline-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trustline-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trustline-app/asyncapi/trustline-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/trustline-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/trustline-app/data-model/trustline-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trustline-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/trustline-app/cli/trustline-app-cli.yml
  title: ''
  type: CLI
  url: cli/trustline-app-cli.yml
- group: design
  href: https://artifacts.apis.io/trustline-app/conventions/trustline-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trustline-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/trustline-app/conventions/trustline-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trustline-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/trustline-app/authentication/trustline-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trustline-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/trustline-app/errors/trustline-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trustline-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trustline-app/conformance/trustline-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trustline-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trustline-app/llms/trustline-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trustline-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/trustline-app/mcp/trustline-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trustline-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trustline-app/well-known/trustline-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trustline-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/trustline-app/hosts/trustline-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trustline-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/trustline-app/vendors/trustline-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trustline-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trustline.app/terms
- group: auth
  title: ''
  type: Security
  url: https://trustline.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trustline.app/privacy
- group: start
  title: ''
  type: Login
  url: https://trustline.app/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://trustline.app/changelog
- group: auth
  href: https://artifacts.apis.io/trustline-app/security/trustline-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trustline-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trustline-app/security/trustline-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustline-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trustline.app
- group: docs
  title: ''
  type: Documentation
  url: https://trustline.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://trustline.app/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://trustline.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://trustline.app/blog
created: '2026-12-07'
description: Trustline provides an e‑signature platform designed for AI agents, enabling contracts to be signed via MCP or REST APIs. The service lets agents send contracts, have clients sign on their phones, and receive signed PDFs with a full audit trail. Pricing starts at $9 per month with a free trial and no per‑document fees, targeting developers who need seamless electronic signatures for automated workflows.
image: https://trustline.app/opengraph-image-pwu6ef?94f8521185fe455e
jsonld:
- class_count: 2
  name: Trustline App Context
  property_count: 9
  slug: trustline-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at trustline.app.
  name: Trustline MCP Server
  slug: trustline-app-mcp-yml
modified: '2026-12-07'
name: Trustline
nav: Providers
network: true
overview: 'Trustline publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Documents API, Ops API, and 3 more. Tagged areas include E-Signature, AI Agents, MCP, REST API, and Digital Contracts.


  The Trustline catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Trustline''s developer surface includes getting-started guide, CLI, authentication, changelog, documentation, API reference, pricing, and 25 more developer resources.'
plans:
- name: Trustline Plans Pricing
  plan_count: 3
  slug: trustline-app-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Trustline API Rules
  rule_count: 59
  severity_counts:
    error: 48
    hint: 0
    info: 6
    warn: 5
  slug: trustline-app-rules
score:
  band: strong
  composite: 54.7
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
    base: 52.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.67
  coverage:
    artifact_dirs: 25
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 63.0
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Trustline Authentication
  slug: trustline-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Trustline Domain Security
  slug: trustline-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Trustline Vulnerability Disclosure
  slug: trustline-app-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: trustline-app-send-document
  slug: trustline-app-send-document
  url: https://artifacts.apis.io/trustline-app/skills/trustline-app-send-document.md
- name: trustline-app-templates-send
  slug: trustline-app-templates-send
  url: https://artifacts.apis.io/trustline-app/skills/trustline-app-templates-send.md
- name: trustline-app-webhooks-setup
  slug: trustline-app-webhooks-setup
  url: https://artifacts.apis.io/trustline-app/skills/trustline-app-webhooks-setup.md
slug: trustline-app
tags:
- E-Signature
- AI Agents
- MCP
- REST API
- Digital Contracts
website: https://trustline.app
---
