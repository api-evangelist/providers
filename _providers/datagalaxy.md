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
    cli: half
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 121
  human_in_the_loop: 8
  name: DataGalaxy Agentic Access
  operation_count: 202
  slug: datagalaxy-agentic-access
  summary_line: 202 operations · 121 acting · 8 human-in-the-loop
api_count: 2
apis:
- description: Hosted MCP server exposing governed catalog, lineage, glossary, tags, relationships, tasks and comments metadata to AI assistants; every request authenticated and inheriting DataGalaxy roles and acces
  name: DataGalaxy MCP Server
  slug: mcp-server
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: Retrieve all attributes (custom or not) defined in your client space. If you need more detail, please consult our <a href='https://datagalaxy.freshdesk.com/solution/articles/35000132213--basics-presen
  name: DataGalaxy Attributes API
  slug: datagalaxy-attributes-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: Generate your access token.
  name: DataGalaxy Authentication API
  slug: datagalaxy-authentication-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: The Campaigns API from DataGalaxy — 10 operation(s) for campaigns.
  name: DataGalaxy Campaigns API
  slug: datagalaxy-campaigns-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: A comment is a piece of ***simple text*** or ***rich text*** adding context or remarks to an object.<br> Comments are visible by other users and members of your team can be mentioned in it. <h4>Rich t
  name: DataGalaxy Comments API
  slug: datagalaxy-comments-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: Manage all of your entities from your technical dictionary. If you need more detail, please consult our <a href='https://datagalaxy.freshdesk.com/solution/articles/35000008563-catalog-module-/en' targ
  name: DataGalaxy Containers API
  slug: datagalaxy-containers-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: Allows to define business rules which characterize the data quality level. Depending on the uses and business constraints, these rules may cover several aspects of the data, such as its integrity, fre
  name: DataGalaxy Data Quality API
  slug: datagalaxy-data-quality-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: Manage all of your functional entities from your processes. If you need more detail, please consult our <a href='https://datagalaxy.freshdesk.com/en/support/solutions/articles/35000019573--basics-data
  name: DataGalaxy Data Processing API
  slug: datagalaxy-dataprocessing-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: Manage the mapping of your data processing via data processing items.
  name: DataGalaxy Data Processing Item API
  slug: datagalaxy-dataprocessingitem-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: Operations for managing feature access rules
  name: DataGalaxy Feature Rules API
  slug: datagalaxy-feature-rules-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: Manage all of your entities from your technical dictionary. If you need more detail, please consult our <a href='https://datagalaxy.freshdesk.com/solution/articles/35000008563-catalog-module-/en' targ
  name: DataGalaxy Fields API
  slug: datagalaxy-fields-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: The FilteredViews API from DataGalaxy — 1 operation(s) for filteredviews.
  name: DataGalaxy Filtered Views API
  slug: datagalaxy-filteredviews-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: Manage all of your functional entities from your business glossary. If you need more detail, please consult our <a href='https://datagalaxy.freshdesk.com/solution/articles/35000130987-glossary-module/
  name: DataGalaxy Glossary API
  slug: datagalaxy-glossary-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: The History API from DataGalaxy — 2 operation(s) for history.
  name: DataGalaxy History API
  slug: datagalaxy-history-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: The Image API from DataGalaxy — 1 operation(s) for image.
  name: DataGalaxy Image API
  slug: datagalaxy-image-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: The Licenses API from DataGalaxy — 1 operation(s) for licenses.
  name: DataGalaxy Licenses API
  slug: datagalaxy-licenses-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: Manage relations between entities thanks to the entity links API. If you need more details on links, please consult our <a href='https://datagalaxy.freshdesk.com/en/support/solutions/articles/35000141
  name: DataGalaxy Links API
  slug: datagalaxy-links-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: Operations for managing object access rules
  name: DataGalaxy Object Rules API
  slug: datagalaxy-object-rules-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: Update attributes of any object type
  name: DataGalaxy Objects API
  slug: datagalaxy-objects-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: Operations for managing the attributes available to object access rules
  name: DataGalaxy Rule Attributes API
  slug: datagalaxy-rule-attributes-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: Simplified synchronisation of your users
  name: DataGalaxy SCIM API
  slug: datagalaxy-scim-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: The Screens API from DataGalaxy — 3 operation(s) for screens.
  name: DataGalaxy Screens API
  slug: datagalaxy-screens-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: The Search API from DataGalaxy — 1 operation(s) for search.
  name: DataGalaxy Search API
  slug: datagalaxy-search-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: Manage all of your entities from your technical dictionary. If you need more detail, please consult our <a href='https://datagalaxy.freshdesk.com/solution/articles/35000008563-catalog-module-/en' targ
  name: DataGalaxy Sources API
  slug: datagalaxy-sources-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: Manage all of your entities from your technical dictionary. If you need more detail, please consult our <a href='https://datagalaxy.freshdesk.com/solution/articles/35000008563-catalog-module-/en' targ
  name: DataGalaxy Structures API
  slug: datagalaxy-structures-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: Tasks can be assigned to team members and linked to DataGalaxy objects.<br> <h4>Rich text format</h4> ***Simple text*** or ***rich text*** descriptions can be added in order to give your tasks some co
  name: DataGalaxy Tasks API
  slug: datagalaxy-tasks-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: 'Teams are group of users with a common role or goal. They can be mentioned in comments or tasks descriptions.<br><br> Teams have three access level: <ul><li><code>limited</code>: All users are allowed'
  name: DataGalaxy Teams API
  slug: datagalaxy-teams-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: The Technologies API from DataGalaxy — 2 operation(s) for technologies.
  name: DataGalaxy Technologies API
  slug: datagalaxy-technologies-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: Manage objects using a Uniform Resource Name (URN).
  name: DataGalaxy URN API
  slug: datagalaxy-urn-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: Manage all of your functional entities from your usage module. If you need more detail, please consult our <a href='https://datagalaxy.freshdesk.com/solution/articles/35000131306-uses-modules/en' targ
  name: DataGalaxy Usage API
  slug: datagalaxy-usage-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: Operations related to user access
  name: DataGalaxy User Access API
  slug: datagalaxy-user-access-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: The Users API from DataGalaxy — 6 operation(s) for users.
  name: DataGalaxy Users API
  slug: datagalaxy-users-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: The Workflows API from DataGalaxy — 3 operation(s) for workflows.
  name: DataGalaxy Workflows API
  slug: datagalaxy-workflows-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: Operations related to workspace access and permissions
  name: DataGalaxy Workspace Access API
  slug: datagalaxy-workspace-access-api
- baseURL: https://api.datagalaxy.com
  baseurl_source: declared
  description: Retrieve your workspaces or projects. If you need more detail, please consult our <a href='https://datagalaxy.freshdesk.com/solution/articles/35000131583--basics-datagalaxy-s-main-concepts-/en' target
  name: DataGalaxy Workspaces API
  slug: datagalaxy-workspaces-api
artifact_total: 53
common:
- group: other
  href: https://artifacts.apis.io/datagalaxy/capabilities/datagalaxy-capability-edges.yml
  title: DataGalaxy Business Capability Map
  type: CapabilityMap
  url: capabilities/datagalaxy-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/datagalaxy/agentic-access/datagalaxy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/datagalaxy-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/datagalaxy/plans/datagalaxy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datagalaxy-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/datagalaxy/rules/datagalaxy-rules.yml
  title: ''
  type: Spectral
  url: rules/datagalaxy-rules.yml
- group: design
  href: https://artifacts.apis.io/datagalaxy/json-ld/datagalaxy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/datagalaxy-context.jsonld
- group: design
  href: https://artifacts.apis.io/datagalaxy/vocabulary/datagalaxy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/datagalaxy-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/datagalaxy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/datagalaxy/data-model/datagalaxy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datagalaxy-data-model.yml
- group: build
  href: https://artifacts.apis.io/datagalaxy/cli/datagalaxy-cli.yml
  title: ''
  type: CLI
  url: cli/datagalaxy-cli.yml
- group: operate
  href: https://artifacts.apis.io/datagalaxy/changelog/datagalaxy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/datagalaxy-changelog.yml
- group: design
  href: https://artifacts.apis.io/datagalaxy/conventions/datagalaxy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/datagalaxy-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.datagalaxy.com/
- group: design
  href: https://artifacts.apis.io/datagalaxy/lifecycle/datagalaxy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/datagalaxy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/datagalaxy/errors/datagalaxy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/datagalaxy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/datagalaxy/conformance/datagalaxy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datagalaxy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/datagalaxy/llms/datagalaxy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datagalaxy-llms.txt
- group: agent
  href: https://artifacts.apis.io/datagalaxy/well-known/datagalaxy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datagalaxy-well-known.yml
- group: other
  href: https://artifacts.apis.io/datagalaxy/hosts/datagalaxy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datagalaxy-hosts.yml
- group: other
  href: https://artifacts.apis.io/datagalaxy/vendors/datagalaxy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datagalaxy-vendors.yml
- group: build
  href: https://artifacts.apis.io/datagalaxy/packages/datagalaxy-packages.yml
  title: ''
  type: SDKs
  url: packages/datagalaxy-packages.yml
- group: build
  href: https://artifacts.apis.io/datagalaxy/packages/datagalaxy-packages.yml
  title: ''
  type: Packages
  url: packages/datagalaxy-packages.yml
- group: auth
  href: https://artifacts.apis.io/datagalaxy/authentication/datagalaxy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datagalaxy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/datagalaxy/security/datagalaxy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/datagalaxy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/datagalaxy/security/datagalaxy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datagalaxy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datagalaxy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.datagalaxy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.datagalaxy.com/catalog/en
- group: docs
  title: ''
  type: APIReference
  url: https://api.datagalaxy.com/v2/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.datagalaxy.com/docs/api/getting-started/before-you-start
- group: company
  title: ''
  type: Blog
  url: https://www.datagalaxy.com/en/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/datagalaxy-lab
- group: commercial
  title: ''
  type: Pricing
  url: https://www.datagalaxy.com/en/datagalaxy-pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datagalaxy.com/en/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.datagalaxy.com/en/legal-notice/
- group: company
  title: ''
  type: Newsroom
  url: https://www.datagalaxy.com/en/press/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.datagalaxy.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.datagalaxy.com/catalog/en/changelogs
- group: start
  title: ''
  type: Login
  url: https://app.datagalaxy.com/
- group: operate
  title: ''
  type: Support
  url: https://docs.datagalaxy.com/catalog/en/collections/1791659854-contact-us
created: '2026-11-24'
description: DataGalaxy is a French data and AI governance company whose platform combines a data catalog, business glossary, automated lineage, data quality monitoring, data products and a marketplace (DataGalaxy Catalog) with AI demand and use-case portfolio management (DataGalaxy Portfolio). It publishes a bearer-token Developer API at api.datagalaxy.com/v2 (OpenAPI 3.0.4, ~200 operations) and markets an MCP server that exposes governed catalog, lineage and glossary context to AI agents.
image: https://www.datagalaxy.com/favicon.ico
json_schemas:
- name: CreateRuleCommand
  property_count: 12
  slug: datagalaxy-create-rule-command
- name: DataProcessingBulkResponse
  property_count: 6
  slug: datagalaxy-data-processing-bulk-response
- name: DataProcessingEntity
  property_count: 15
  slug: datagalaxy-data-processing-entity
- name: Rule
  property_count: 15
  slug: datagalaxy-rule
- name: SearchBody
  property_count: 7
  slug: datagalaxy-search-body
- name: Technology
  property_count: 13
  slug: datagalaxy-technology
jsonld:
- class_count: 120
  name: Datagalaxy Context
  property_count: 188
  slug: datagalaxy-context
layout: provider
mcp_servers:
- description: DataGalaxy markets a hosted MCP server exposing governed catalog, lineage and business glossary context to AI agents (semantic and natural-language search, object details, tags and classifications, re
  name: DataGalaxy MCP Server
  slug: datagalaxy-mcp-server
modified: '2026-11-24'
name: DataGalaxy
nav: Providers
network: true
overview: 'DataGalaxy publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including Attributes API, Authentication API, Campaigns API, and 32 more. Tagged areas include Company, Data Catalog, Data Governance, Metadata, and Data Lineage.


  The DataGalaxy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DataGalaxy''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 32 more developer resources.'
plans:
- name: DataGalaxy Plans Pricing
  plan_count: 3
  slug: datagalaxy-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: DataGalaxy Rate Limits
  slug: datagalaxy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: DataGalaxy API Rules
  rule_count: 64
  severity_counts:
    error: 37
    hint: 0
    info: 8
    warn: 19
  slug: datagalaxy-rules
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 60.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.05
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 73.0
    developer_ergonomics: 73.8
    discoverability: 76.7
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 34
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: DataGalaxy Authentication
  slug: datagalaxy-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: DataGalaxy Domain Security
  slug: datagalaxy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: DataGalaxy Trust Center
  slug: datagalaxy-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: datagalaxy-bulk-load-sources
  slug: datagalaxy-bulk-load-sources
  url: https://artifacts.apis.io/datagalaxy/skills/datagalaxy-bulk-load-sources.md
- name: datagalaxy-catalog-inventory
  slug: datagalaxy-catalog-inventory
  url: https://artifacts.apis.io/datagalaxy/skills/datagalaxy-catalog-inventory.md
- name: datagalaxy-search
  slug: datagalaxy-search
  url: https://artifacts.apis.io/datagalaxy/skills/datagalaxy-search.md
slug: datagalaxy
tags:
- Company
- Data Catalog
- Data Governance
- Metadata
- Data Lineage
- Business Glossary
- AI Governance
- MCP
website: https://datagalaxy.com/
---
