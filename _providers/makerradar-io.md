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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: MakerRadar Agentic Access
  operation_count: 48
  slug: makerradar-io-agentic-access
  summary_line: 48 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.makerradar.io/v1
  baseurl_source: declared
  description: 'The account an agent token acts for. Needs `Authorization: Bearer mr_…`, a token the person approved.'
  name: MakerRadar Account API
  slug: makerradar-io-account-api
- baseURL: https://api.makerradar.io/v1
  baseurl_source: declared
  description: Prices, and checkouts an agent starts for its person to pay. An agent never pays.
  name: MakerRadar Billing API
  slug: makerradar-io-billing-api
- baseURL: https://api.makerradar.io/v1
  baseurl_source: declared
  description: The Blog API from MakerRadar, for blog.
  name: MakerRadar Blog API
  slug: makerradar-io-blog-api
- baseURL: https://api.makerradar.io/v1
  baseurl_source: declared
  description: What the directory's products are grouped by.
  name: MakerRadar Categories API
  slug: makerradar-io-categories-api
- baseURL: https://api.makerradar.io/v1
  baseurl_source: declared
  description: The Collections API from MakerRadar, for collections.
  name: MakerRadar Collections API
  slug: makerradar-io-collections-api
- baseURL: https://api.makerradar.io/v1
  baseurl_source: declared
  description: Listing drafts an agent prepares for a person to submit.
  name: MakerRadar Drafts API
  slug: makerradar-io-drafts-api
- baseURL: https://api.makerradar.io/v1
  baseurl_source: declared
  description: The Honors API from MakerRadar, for honors.
  name: MakerRadar Honors API
  slug: makerradar-io-honors-api
- baseURL: https://api.makerradar.io/v1
  baseurl_source: declared
  description: The weekly launch boards.
  name: MakerRadar Launches API
  slug: makerradar-io-launches-api
- baseURL: https://api.makerradar.io/v1
  baseurl_source: declared
  description: The Makers API from MakerRadar, for makers.
  name: MakerRadar Makers API
  slug: makerradar-io-makers-api
- baseURL: https://api.makerradar.io/v1
  baseurl_source: declared
  description: Listed products — the directory.
  name: MakerRadar Products API
  slug: makerradar-io-products-api
- baseURL: https://api.makerradar.io/v1
  baseurl_source: declared
  description: The Reference API from MakerRadar, for reference.
  name: MakerRadar Reference API
  slug: makerradar-io-reference-api
- baseURL: https://api.makerradar.io/v1
  baseurl_source: declared
  description: The Reports API from MakerRadar, for reports.
  name: MakerRadar Reports API
  slug: makerradar-io-reports-api
- baseURL: https://api.makerradar.io/v1
  baseurl_source: declared
  description: The Taxonomy API from MakerRadar, for taxonomy.
  name: MakerRadar Taxonomy API
  slug: makerradar-io-taxonomy-api
- baseURL: https://api.makerradar.io/v1
  baseurl_source: declared
  description: The Tools API from MakerRadar, for tools.
  name: MakerRadar Tools API
  slug: makerradar-io-tools-api
artifact_total: 34
common:
- group: agent
  href: https://artifacts.apis.io/makerradar-io/agentic-access/makerradar-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/makerradar-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/makerradar-io/rate-limits/makerradar-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/makerradar-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/makerradar-io/plans/makerradar-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/makerradar-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/makerradar-io/rules/makerradar-io-rules.yml
  title: ''
  type: Spectral
  url: rules/makerradar-io-rules.yml
- group: design
  href: https://artifacts.apis.io/makerradar-io/json-ld/makerradar-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/makerradar-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/makerradar-io/vocabulary/makerradar-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/makerradar-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/makerradar-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/makerradar-io/data-model/makerradar-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/makerradar-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/makerradar-io/cli/makerradar-io-cli.yml
  title: ''
  type: CLI
  url: cli/makerradar-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/makerradar-io/changelog/makerradar-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/makerradar-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/makerradar-io/conventions/makerradar-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/makerradar-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://makerradar.io/terms
- group: auth
  href: https://artifacts.apis.io/makerradar-io/scopes/makerradar-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/makerradar-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/makerradar-io/lifecycle/makerradar-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/makerradar-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/makerradar-io/lifecycle/makerradar-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/makerradar-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/makerradar-io/errors/makerradar-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/makerradar-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/makerradar-io/errors/makerradar-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/makerradar-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/makerradar-io/conformance/makerradar-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/makerradar-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/makerradar-io/overlays/makerradar-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/makerradar-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/makerradar-io/llms/makerradar-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/makerradar-io-llms.txt
- group: build
  href: https://artifacts.apis.io/makerradar-io/mcp/makerradar-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/makerradar-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/makerradar-io/mcp/makerradar-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/makerradar-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/makerradar-io/well-known/makerradar-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/makerradar-io-security.txt
- group: agent
  href: https://artifacts.apis.io/makerradar-io/well-known/makerradar-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/makerradar-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/makerradar-io/hosts/makerradar-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/makerradar-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/makerradar-io/integrations/makerradar-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/makerradar-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/makerradar-io/vendors/makerradar-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/makerradar-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/makerradar-io/packages/makerradar-io-packages.yml
  title: ''
  type: SDKs
  url: packages/makerradar-io-packages.yml
- group: build
  href: https://artifacts.apis.io/makerradar-io/packages/makerradar-io-packages.yml
  title: ''
  type: Packages
  url: packages/makerradar-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/makerradar-io/authentication/makerradar-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/makerradar-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/makerradar-io/security/makerradar-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/makerradar-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/makerradar-io/security/makerradar-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makerradar-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://makerradar.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://makerradar.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://makerradar.io/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://makerradar.io/how-it-works
- group: operate
  title: ''
  type: Support
  url: https://makerradar.io/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://makerradar.io/faq
- group: company
  title: ''
  type: Blog
  url: https://makerradar.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/makerradar-io
- group: commercial
  title: ''
  type: Pricing
  url: https://makerradar.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://makerradar.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://makerradar.io/privacy
created: '2026-12-25'
description: MakerRadar is a weekly product launch platform and startup directory. Makers list apps, SaaS, developer tools, shops and services for free, the community ranks each week's launches by upvotes, and every listing gets a permanent, search-friendly page designed to be found on Google and in AI assistant answers. Paid placements are labelled and never change a rank. MakerRadar publishes a developer portal for developers and AI agents, with a public API, an MCP server, a command-line tool and llms.txt indexes.
image: https://makerradar.io/apple-icon.png
json_schemas:
- name: LocalToolAnswer
  property_count: 3
  slug: makerradar-io-local-tool-answer
- name: ProductDetail
  property_count: 17
  slug: makerradar-io-product-detail
- name: Product
  property_count: 10
  slug: makerradar-io-product
- name: ToolInfo
  property_count: 11
  slug: makerradar-io-tool-info
- name: ToolReport
  property_count: 10
  slug: makerradar-io-tool-report
- name: ToolTarget
  property_count: 14
  slug: makerradar-io-tool-target
jsonld:
- class_count: 40
  name: Makerradar Io Context
  property_count: 140
  slug: makerradar-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.makerradar.io; 114 tools listed.
  name: MakerRadar MCP Server
  slug: makerradar-mcp-server
modified: '2026-12-25'
name: MakerRadar
nav: Providers
network: true
overview: 'MakerRadar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, Billing API, Blog API, and 11 more. Tagged areas include Company, Product Launches, Startup Directory, Software-as-a-Service, and Developer Tools.


  The MakerRadar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MakerRadar''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, support, engineering blog, and 36 more developer resources.'
plans:
- name: MakerRadar Plans Pricing
  plan_count: 10
  slug: makerradar-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: MakerRadar Rate Limits
  slug: makerradar-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: MakerRadar API Rules
  rule_count: 61
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 5
  slug: makerradar-io-rules
scopes:
- name: MakerRadar Scopes
  scope_count: 4
  slug: makerradar-io-scopes
  summary_line: 4 scopes
score:
  band: exemplar
  composite: 67.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.1
      facet: regulatory
      mean: 15.1
      score: 42.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.78
  coverage:
    artifact_dirs: 31
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 79.4
    developer_ergonomics: 72.1
    discoverability: 85.0
    operational_transparency: 54.8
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
      total: 14
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: MakerRadar Authentication
  slug: makerradar-io-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: MakerRadar Domain Security
  slug: makerradar-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MakerRadar Vulnerability Disclosure
  slug: makerradar-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: check-a-site
  slug: makerradar-io-check-a-site
  url: https://artifacts.apis.io/makerradar-io/skills/makerradar-io-check-a-site.md
- name: connect-account
  slug: makerradar-io-connect-account
  url: https://artifacts.apis.io/makerradar-io/skills/makerradar-io-connect-account.md
- name: find-products
  slug: makerradar-io-find-products
  url: https://artifacts.apis.io/makerradar-io/skills/makerradar-io-find-products.md
- name: list-a-product
  slug: makerradar-io-list-a-product
  url: https://artifacts.apis.io/makerradar-io/skills/makerradar-io-list-a-product.md
slug: makerradar-io
tags:
- Company
- Product Launches
- Startup Directory
- Software-as-a-Service
- Developer Tools
- Community
- MCP
website: https://makerradar.io/
---
