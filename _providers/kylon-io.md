---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Kylon Agentic Access
  operation_count: 15
  slug: kylon-io-agentic-access
  summary_line: 15 operations · 5 acting
api_count: 2
apis:
- baseURL: https://kylon.io
  baseurl_source: declared
  description: Public Kylon use cases and pricing information.
  name: Kylon Catalog API
  slug: kylon-io-catalog-api
- baseURL: https://api.kylon.io
  baseurl_source: declared
  description: The Connections API from Kylon, for connections.
  name: Kylon Connections API
  slug: kylon-io-connections-api
- baseURL: https://kylon.io
  baseurl_source: declared
  description: Evaluate or submit a Kylon product demo request (supports sandbox dry_run mode).
  name: Kylon Demo API
  slug: kylon-io-demo-api
- baseURL: https://api.kylon.io
  baseurl_source: declared
  description: The Execution API from Kylon, for execution.
  name: Kylon Execution API
  slug: kylon-io-execution-api
- baseURL: https://kylon.io
  baseurl_source: declared
  description: Searchable Kylon Help Center articles.
  name: Kylon Help Center API
  slug: kylon-io-help-center-api
- baseURL: https://api.kylon.io
  baseurl_source: declared
  description: The Toolkits API from Kylon, for toolkits.
  name: Kylon Toolkits API
  slug: kylon-io-toolkits-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/kylon-io/agentic-access/kylon-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kylon-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/kylon-io/plans/kylon-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kylon-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kylon-io/rules/kylon-io-rules.yml
  title: ''
  type: Spectral
  url: rules/kylon-io-rules.yml
- group: design
  href: https://artifacts.apis.io/kylon-io/json-ld/kylon-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kylon-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/kylon-io/vocabulary/kylon-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kylon-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kylon-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kylon-io/data-model/kylon-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kylon-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/kylon-io/cli/kylon-io-cli.yml
  title: ''
  type: CLI
  url: cli/kylon-io-cli.yml
- group: design
  href: https://artifacts.apis.io/kylon-io/conventions/kylon-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kylon-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/kylon-io/conventions/kylon-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kylon-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.kylon.io/
- group: auth
  href: https://artifacts.apis.io/kylon-io/authentication/kylon-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kylon-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/kylon-io/errors/kylon-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kylon-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kylon-io/conformance/kylon-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kylon-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kylon-io/llms/kylon-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kylon-io-llms.txt
- group: other
  href: https://artifacts.apis.io/kylon-io/a2a/kylon-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kylon-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/kylon-io/mcp/kylon-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kylon-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kylon-io/well-known/kylon-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kylon-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/kylon-io/hosts/kylon-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kylon-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/kylon-io/vendors/kylon-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kylon-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kylon.io/terms
- group: operate
  title: ''
  type: Support
  url: https://kylon.io/help
- group: auth
  title: ''
  type: Security
  url: https://kylon.io/security
- group: start
  title: ''
  type: Sandbox
  url: https://kylon.io/product/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kylon.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://kylon.io/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KylonAI
- group: operate
  title: ''
  type: ChangeLog
  url: https://kylon.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://kylon.io/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kylon.io/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kylon.io/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kylon.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.kylon.io\
- group: auth
  href: https://artifacts.apis.io/kylon-io/security/kylon-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kylon-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kylon-io/security/kylon-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kylon-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kylon.io/
created: '2026-12-25'
description: Kylon provides an AI‑operating system that unifies people and autonomous agents within a shared workspace. Teams can connect thousands of tools such as Gmail, Slack, GitHub and custom APIs, enabling agents to automate workflows, manage knowledge, and handle routine business tasks like invoicing, lead follow‑up, and customer support. The platform offers a web app, desktop, and mobile clients, with a CLI for power users, and supports building custom integrations via its extensive tool library. Kylon aims to boost productivity for small to midsize businesses and agencies by letting AI agents act as collaborative coworkers across finance, sales, marketing, and operations.
image: https://kylon.io/og/kylon-home-designer-20261009.png
json_schemas:
- name: DemoRequestInput
  property_count: 8
  slug: kylon-io-demo-request-input
- name: DemoRequestResult
  property_count: 5
  slug: kylon-io-demo-request-result
- name: HelpArticleSummary
  property_count: 7
  slug: kylon-io-help-article-summary
- name: PricingCatalog
  property_count: 10
  slug: kylon-io-pricing-catalog
- name: UseCaseDetail
  property_count: 9
  slug: kylon-io-use-case-detail
- name: UseCaseSummary
  property_count: 7
  slug: kylon-io-use-case-summary
jsonld:
- class_count: 21
  name: Kylon Io Context
  property_count: 82
  slug: kylon-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at kylon.io.
  name: Kylon MCP Server
  slug: kylon-io-mcp-yml
modified: '2026-12-25'
name: Kylon
nav: Providers
network: true
overview: 'Kylon publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Catalog API, Connections API, Demo API, and 3 more. Tagged areas include Artificial Intelligence, Automation, Collaboration, Productivity, and Software-as-a-Service.


  The Kylon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kylon''s developer surface includes CLI, authentication, support, sandbox, pricing, changelog, engineering blog, and 29 more developer resources.'
plans:
- name: Kylon Plans Pricing
  plan_count: 8
  slug: kylon-io-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Kylon API Rules
  rule_count: 60
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 2
  slug: kylon-io-rules
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.28
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 73.8
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Kylon Authentication
  slug: kylon-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Kylon Domain Security
  slug: kylon-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Kylon Trust Center
  slug: kylon-io-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 1
skills:
- name: kylon-io-demo-request-flow
  slug: kylon-io-demo-request-flow
  url: https://artifacts.apis.io/kylon-io/skills/kylon-io-demo-request-flow.md
slug: kylon-io
tags:
- Artificial Intelligence
- Automation
- Collaboration
- Productivity
- Software-as-a-Service
website: https://kylon.io/
---
