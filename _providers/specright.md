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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'REST API over Specright''s specification data. Forty-six operations across six areas: token issuance, specifications, spec families (BOM / finished good), suppliers, a generic /objects/{api-name} endpo'
  name: Specright API
  slug: specright-api
artifact_total: 10
common:
- group: company
  title: ''
  type: Website
  url: https://www.specright.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.specright.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.specright.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.specright.com/api-reference
- group: commercial
  title: ''
  type: Pricing
  url: https://www.specright.com/plans-pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.specright.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.specright.com/privacy-notice/
- group: operate
  title: ''
  type: Support
  url: https://www.specright.com/customer-support/
- group: company
  title: ''
  type: Blog
  url: https://www.specright.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.specright.com/feed/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.specright.com/
- group: agent
  href: https://artifacts.apis.io/specright/mcp/specright-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/specright-mcp.yml
- group: agent
  href: https://artifacts.apis.io/specright/well-known/specright-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/specright-well-known.yml
- group: auth
  href: https://artifacts.apis.io/specright/authentication/specright-authentication.yml
  title: ''
  type: Authentication
  url: authentication/specright-authentication.yml
- group: auth
  href: https://artifacts.apis.io/specright/scopes/specright-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/specright-scopes.yml
- group: design
  href: https://artifacts.apis.io/specright/errors/specright-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/specright-error-codes.yml
- group: design
  href: https://artifacts.apis.io/specright/conventions/specright-conventions.yml
  title: ''
  type: Conventions
  url: conventions/specright-conventions.yml
- group: design
  href: https://artifacts.apis.io/specright/data-model/specright-data-model.yml
  title: ''
  type: DataModel
  url: data-model/specright-data-model.yml
- group: design
  href: https://artifacts.apis.io/specright/lifecycle/specright-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/specright-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/specright/changelog/specright-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/specright-changelog.yml
- group: operate
  href: https://artifacts.apis.io/specright/rate-limits/specright-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/specright-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/specright/plans/specright-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/specright-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/specright/sandbox/specright-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/specright-sandbox.yml
- group: design
  href: https://artifacts.apis.io/specright/conformance/specright-conformance.yml
  title: ''
  type: Conformance
  url: conformance/specright-conformance.yml
- group: build
  href: https://artifacts.apis.io/specright/packages/specright-packages.yml
  title: ''
  type: Packages
  url: packages/specright-packages.yml
- group: agent
  href: https://artifacts.apis.io/specright/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/specright/llms/specright-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/specright-llms.txt
- group: auth
  href: https://artifacts.apis.io/specright/security/specright-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/specright-domain-security.yml
created: '2026-08-28'
description: 'Specright is a specification data management (SDM) platform that centralizes the specifications behind a physical product — raw materials, ingredients, formulas, packaging components, finished goods and the bills of materials that connect them — and shares them across a company''s suppliers, co-manufacturers and internal teams. Founded in 2015 and headquartered in Tustin, California, the platform is built on Salesforce, which surfaces directly in its API: records are addressed by Salesforce IDs or by a configurable external ID, and field names carry the specright__*__c managed-package prefix. Specright publishes a REST API at api.specright.com/v1 covering specifications, spec families, suppliers, a generic object endpoint that reaches any configured Specright object, file retrieval and asynchronous CSV bulk jobs, documented through a developer portal at developer.specright.com. It also serves an OAuth-protected Model Context Protocol endpoint from its marketing site.'
image: https://www.specright.com/wp-content/uploads/2026/04/AI-Specright-1-scaled.png
layout: provider
mcp_servers:
- description: Specright serves two live Model Context Protocol endpoints from the WordPress REST API behind its marketing site, www.specright.com. Both were discovered from the site's own RFC 9728 protected-resourc
  name: Specright MCP server
  slug: specright-mcp-server
modified: '2026-08-28'
name: Specright
nav: Providers
network: true
overview: 'Specright is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Specification Management, Supply Chain, Packaging, and PLM.


  Specright''s developer surface includes documentation, API reference, pricing, support, engineering blog, authentication, changelog, and 21 more developer resources.'
plans:
- name: Specright Plans Pricing
  plan_count: 3
  slug: specright-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Specright Rate Limits
  slug: specright-rate-limits
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 28.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.51
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.3
    discoverability: 68.3
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 30.5
  provenance:
    conformance: first-party
    mcp: site-plugin
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/specright/specright-2026-09-02T160357.png
security:
- kind: authentication
  name: Specright Authentication
  slug: specright-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Specright Domain Security
  slug: specright-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: specright-bulk-jobs
  slug: specright-bulk-jobs
  url: https://artifacts.apis.io/specright/skills/specright-bulk-jobs.md
- name: specright-discover-tenant-schema
  slug: specright-discover-tenant-schema
  url: https://artifacts.apis.io/specright/skills/specright-discover-tenant-schema.md
- name: specright-query-specifications
  slug: specright-query-specifications
  url: https://artifacts.apis.io/specright/skills/specright-query-specifications.md
- name: specright-upsert-records
  slug: specright-upsert-records
  url: https://artifacts.apis.io/specright/skills/specright-upsert-records.md
slug: specright
tags:
- Company
- Specification Management
- Supply Chain
- Packaging
- PLM
- Manufacturing
- Sustainability
- Supplier Collaboration
- Bill of Materials
- Salesforce
- Enterprise Software
website: https://www.specright.com/
---
