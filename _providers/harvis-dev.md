---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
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
    consent_identity: signal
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
  score: 32.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 2
  name: Harvis Agentic Access
  operation_count: 23
  slug: harvis-dev-agentic-access
  summary_line: 23 operations · 13 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://harvis.dev
  baseurl_source: declared
  description: The files of one site.
  name: Harvis Files API
  slug: harvis-dev-files-api
- baseURL: https://harvis.dev
  baseurl_source: declared
  description: 'Account API keys. Session-only: a key cannot mint another key.'
  name: Harvis Keys API
  slug: harvis-dev-keys-api
- baseURL: https://harvis.dev
  baseurl_source: declared
  description: Checking that a credential works.
  name: Harvis Meta API
  slug: harvis-dev-meta-api
- baseURL: https://harvis.dev
  baseurl_source: declared
  description: Creating, deploying and managing hosted sites.
  name: Harvis Sites API
  slug: harvis-dev-sites-api
- baseURL: https://harvis.dev
  baseurl_source: declared
  description: What visitors typed into a <form harvis-form>.
  name: Harvis Submissions API
  slug: harvis-dev-submissions-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/harvis-dev/capabilities/harvis-dev-capability-edges.yml
  title: Harvis Business Capability Map
  type: CapabilityMap
  url: capabilities/harvis-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/harvis-dev/agentic-access/harvis-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/harvis-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/harvis-dev/plans/harvis-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/harvis-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/harvis-dev/rules/harvis-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/harvis-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/harvis-dev/json-ld/harvis-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/harvis-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/harvis-dev/vocabulary/harvis-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/harvis-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/harvis-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/harvis-dev/data-model/harvis-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/harvis-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/harvis-dev/errors/harvis-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/harvis-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/harvis-dev/conformance/harvis-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/harvis-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/harvis-dev/llms/harvis-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/harvis-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/harvis-dev/mcp/harvis-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/harvis-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/harvis-dev/well-known/harvis-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/harvis-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/harvis-dev/hosts/harvis-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/harvis-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/harvis-dev/vendors/harvis-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/harvis-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/harvis-dev/packages/harvis-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/harvis-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/harvis-dev/packages/harvis-dev-packages.yml
  title: ''
  type: Packages
  url: packages/harvis-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://harvis.dev/legal/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.harvis.dev/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://harvis.dev/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://harvis.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://harvis.dev/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/harvis-io
- group: company
  title: ''
  type: Blog
  url: https://blog.harvis.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.harvis.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.harvis.dev/llms.txt
- group: auth
  href: https://artifacts.apis.io/harvis-dev/authentication/harvis-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/harvis-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/harvis-dev/security/harvis-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harvis-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://harvis.dev/
created: '2026-11-10'
description: Harvis provides a simple service to deploy any folder of static files with a single command, generating a live URL instantly. It offers an HTTP API and an MCP server for agents, requiring no account, configuration, or build pipeline. The platform emphasizes quick sharing, developer-friendly tooling, and supports custom domains for production use.
image: https://harvis.dev/og-image.png
json_schemas:
- name: AddFilesInput
  property_count: 2
  slug: harvis-dev-add-files-input
- name: ApiIndex
  property_count: 4
  slug: harvis-dev-api-index
- name: CreateSiteInput
  property_count: 3
  slug: harvis-dev-create-site-input
- name: DeploySiteInput
  property_count: 3
  slug: harvis-dev-deploy-site-input
- name: ImportSiteInput
  property_count: 2
  slug: harvis-dev-import-site-input
- name: SubmissionSummary
  property_count: 3
  slug: harvis-dev-submission-summary
jsonld:
- class_count: 29
  name: Harvis Dev Context
  property_count: 43
  slug: harvis-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at harvis.dev.
  name: Harvis MCP Server
  slug: harvis-dev-mcp-yml
modified: '2026-11-10'
name: Harvis
nav: Providers
network: true
overview: 'Harvis publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Files API, Keys API, Meta API, and 2 more. Tagged areas include Company, Deployment, Static Sites, and Developer Tools.


  The Harvis catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Harvis'' developer surface includes pricing, engineering blog, documentation, API reference, authentication, and 24 more developer resources.'
plans:
- name: Harvis Plans Pricing
  plan_count: 5
  slug: harvis-dev-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Harvis API Rules
  rule_count: 53
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 3
  slug: harvis-dev-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.83
  coverage:
    artifact_dirs: 25
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.3
    developer_ergonomics: 39.0
    discoverability: 66.7
    operational_transparency: 19.0
  previous_composite: 49.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/harvis-dev/harvis-dev-2026-12-08T213943.png
security:
- kind: authentication
  name: Harvis Authentication
  slug: harvis-dev-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Harvis Domain Security
  slug: harvis-dev-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: harvis-dev-files-manage
  slug: harvis-dev-files-manage
  url: https://artifacts.apis.io/harvis-dev/skills/harvis-dev-files-manage.md
- name: harvis-dev-manage-keys
  slug: harvis-dev-manage-keys
  url: https://artifacts.apis.io/harvis-dev/skills/harvis-dev-manage-keys.md
slug: harvis-dev
tags:
- Company
- Deployment
- Static Sites
- Developer Tools
website: https://harvis.dev/
---
