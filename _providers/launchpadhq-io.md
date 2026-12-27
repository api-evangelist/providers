---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Launchpad HQ Agentic Access
  operation_count: 15
  slug: launchpadhq-io-agentic-access
  summary_line: 15 operations
api_count: 1
apis:
- description: Read-only remote Model Context Protocol server over Streamable HTTP (stateless, POST only, no authentication) that lets AI assistants search the Launchpad HQ catalog, compare tools side by side, get d
  name: Launchpad HQ MCP Connector
  slug: launchpad-hq-mcp-connector
- baseURL: https://www.launchpadhq.io/data/v1
  baseurl_source: declared
  description: The Catalog.json API from Launchpad HQ, for catalog.json.
  name: Launchpad HQ Catalog.json API
  slug: launchpadhq-io-catalog-json-api
- baseURL: https://www.launchpadhq.io/data/v1
  baseurl_source: declared
  description: The Compare API from Launchpad HQ, for compare.
  name: Launchpad HQ Compare API
  slug: launchpadhq-io-compare-api
- baseURL: https://www.launchpadhq.io/data/v1
  baseurl_source: declared
  description: The Guides API from Launchpad HQ, for guides.
  name: Launchpad HQ Guides API
  slug: launchpadhq-io-guides-api
- baseURL: https://www.launchpadhq.io/data/v1
  baseurl_source: declared
  description: The Index.json API from Launchpad HQ, for index.json.
  name: Launchpad HQ Index.json API
  slug: launchpadhq-io-index-json-api
- baseURL: https://www.launchpadhq.io/data/v1
  baseurl_source: declared
  description: The Models API from Launchpad HQ, for models.
  name: Launchpad HQ Models API
  slug: launchpadhq-io-models-api
- baseURL: https://www.launchpadhq.io/data/v1
  baseurl_source: declared
  description: The Openapi.json API from Launchpad HQ, for openapi.json.
  name: Launchpad HQ Openapi.json API
  slug: launchpadhq-io-openapi-json-api
- baseURL: https://www.launchpadhq.io/data/v1
  baseurl_source: declared
  description: The Quiz.json API from Launchpad HQ, for quiz.json.
  name: Launchpad HQ Quiz.json API
  slug: launchpadhq-io-quiz-json-api
- baseURL: https://www.launchpadhq.io/data/v1
  baseurl_source: declared
  description: The Schema API from Launchpad HQ, for schema.
  name: Launchpad HQ Schema API
  slug: launchpadhq-io-schema-api
- baseURL: https://www.launchpadhq.io/data/v1
  baseurl_source: declared
  description: The Tools API from Launchpad HQ, for tools.
  name: Launchpad HQ Tools API
  slug: launchpadhq-io-tools-api
- baseURL: https://www.launchpadhq.io/data/v1
  baseurl_source: declared
  description: The Workflows API from Launchpad HQ, for workflows.
  name: Launchpad HQ Workflows API
  slug: launchpadhq-io-workflows-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/launchpadhq-io/agentic-access/launchpadhq-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/launchpadhq-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/launchpadhq-io/rate-limits/launchpadhq-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/launchpadhq-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/launchpadhq-io/plans/launchpadhq-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/launchpadhq-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/launchpadhq-io/rules/launchpadhq-io-rules.yml
  title: ''
  type: Spectral
  url: rules/launchpadhq-io-rules.yml
- group: design
  href: https://artifacts.apis.io/launchpadhq-io/json-ld/launchpadhq-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/launchpadhq-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/launchpadhq-io/vocabulary/launchpadhq-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/launchpadhq-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/launchpadhq-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/launchpadhq-io/data-model/launchpadhq-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/launchpadhq-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/launchpadhq-io/changelog/launchpadhq-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/launchpadhq-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/launchpadhq-io/conventions/launchpadhq-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/launchpadhq-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/launchpadhq-io/authentication/launchpadhq-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/launchpadhq-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/launchpadhq-io/lifecycle/launchpadhq-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/launchpadhq-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/launchpadhq-io/lifecycle/launchpadhq-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/launchpadhq-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/launchpadhq-io/errors/launchpadhq-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/launchpadhq-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/launchpadhq-io/conformance/launchpadhq-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/launchpadhq-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/launchpadhq-io/overlays/launchpadhq-io-data-feed-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/launchpadhq-io-data-feed-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/launchpadhq-io/llms/launchpadhq-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/launchpadhq-io-llms.txt
- group: build
  href: https://artifacts.apis.io/launchpadhq-io/mcp/launchpadhq-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/launchpadhq-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/launchpadhq-io/mcp/launchpadhq-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/launchpadhq-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/launchpadhq-io/hosts/launchpadhq-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/launchpadhq-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/launchpadhq-io/vendors/launchpadhq-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/launchpadhq-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.launchpadhq.io/
- group: auth
  href: https://artifacts.apis.io/launchpadhq-io/security/launchpadhq-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/launchpadhq-io-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.launchpadhq.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.launchpadhq.io/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://www.launchpadhq.io/connector
- group: operate
  title: ''
  type: Support
  url: https://www.launchpadhq.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.launchpadhq.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.launchpadhq.io/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.launchpadhq.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.launchpadhq.io/sign-in
- group: commercial
  title: ''
  type: Pricing
  url: https://www.launchpadhq.io/developers
- group: operate
  title: ''
  type: Contact
  url: https://www.launchpadhq.io/contact
- group: company
  title: ''
  type: About
  url: https://www.launchpadhq.io/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.launchpadhq.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.launchpadhq.io/privacy
created: '2026-12-25'
description: Launchpad HQ is a free, independent directory of AI tools for beginners and budget-conscious users, operated by Lakeside Innovation Labs LLC (Texas). It catalogs writing, image, video, audio, code, research, meeting and automation tools with dated, vendor-sourced plans, prices and free tiers, plus comparisons, getting-started guides, workflow templates and a model reference. The catalog is published as a free, read-only, keyless JSON data feed described by OpenAPI 3.1 and JSON Schema, a read-only remote MCP connector over Streamable HTTP, llms.txt and Markdown versions of its pages.
image: https://www.launchpadhq.io/brand/launchpad-hq-512.png
json_schemas:
- name: Launchpad HQ tool
  property_count: 43
  slug: launchpadhq-io-tool
jsonld:
- class_count: 15
  name: Launchpadhq Io Context
  property_count: 98
  slug: launchpadhq-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.launchpadhq.io over streamable HTTP; 4 tools listed.
  name: Launchpad HQ MCP connector
  slug: launchpad-hq
modified: '2026-12-25'
name: Launchpad HQ
nav: Providers
network: true
overview: 'Launchpad HQ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Catalog.json API, Compare API, Guides API, and 8 more. Tagged areas include Company, AI Tools, Directory, Pricing Data, and Open Data.


  The Launchpad HQ catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Launchpad HQ''s developer surface includes changelog, authentication, documentation, getting-started guide, support, signup flow, pricing, and 29 more developer resources.'
plans:
- name: Launchpad HQ Plans Pricing
  plan_count: 1
  slug: launchpadhq-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: Launchpad HQ Rate Limits
  slug: launchpadhq-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Launchpad HQ API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: launchpadhq-io-rules
score:
  band: strong
  composite: 54.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.08
      facet: regulatory
      mean: 13.3
      score: 27.2
      weight: 0.15
    base: 52.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.85
  coverage:
    artifact_dirs: 27
    catalog_earned: 69.8
    catalog_earned_first_party: 16.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 62.7
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Launchpad HQ Authentication
  slug: launchpadhq-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Launchpad HQ Domain Security
  slug: launchpadhq-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: compare-ai-tools
  slug: launchpadhq-io-compare-ai-tools
  url: https://artifacts.apis.io/launchpadhq-io/skills/launchpadhq-io-compare-ai-tools.md
- name: look-up-ai-tool-pricing
  slug: launchpadhq-io-look-up-ai-tool-pricing
  url: https://artifacts.apis.io/launchpadhq-io/skills/launchpadhq-io-look-up-ai-tool-pricing.md
slug: launchpadhq-io
tags:
- Company
- AI Tools
- Directory
- Pricing Data
- Open Data
- MCP
- Agent-Native
- Comparisons
website: https://www.launchpadhq.io/
---
