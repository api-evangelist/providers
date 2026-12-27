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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: The Jobs API Agentic Access
  operation_count: 13
  slug: thejobsapi-com-agentic-access
  summary_line: 13 operations
api_count: 1
apis:
- baseURL: https://api.thejobsapi.com
  baseurl_source: declared
  description: 'Polling feeds for keeping your own copy of the catalogue: new, modified and expired jobs.'
  name: The Jobs API Feeds API
  slug: thejobsapi-com-feeds-api
- baseURL: https://api.thejobsapi.com
  baseurl_source: declared
  description: Employers in the catalogue.
  name: The Jobs API Organizations API
  slug: thejobsapi-com-organizations-api
- baseURL: https://api.thejobsapi.com
  baseurl_source: declared
  description: Query the live catalogue and follow its change log.
  name: The Jobs API Search API
  slug: thejobsapi-com-search-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/thejobsapi-com/agentic-access/thejobsapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thejobsapi-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/thejobsapi-com/plans/thejobsapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thejobsapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/thejobsapi-com/rules/thejobsapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/thejobsapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/thejobsapi-com/json-ld/thejobsapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thejobsapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/thejobsapi-com/vocabulary/thejobsapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thejobsapi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/thejobsapi-com/data-model/thejobsapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thejobsapi-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/thejobsapi-com/changelog/thejobsapi-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/thejobsapi-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/thejobsapi-com/conventions/thejobsapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thejobsapi-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://thejobsapi.com/trust
- group: auth
  href: https://artifacts.apis.io/thejobsapi-com/authentication/thejobsapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thejobsapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/thejobsapi-com/errors/thejobsapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thejobsapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thejobsapi-com/conformance/thejobsapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thejobsapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thejobsapi-com/llms/thejobsapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thejobsapi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/thejobsapi-com/mcp/thejobsapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/thejobsapi-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/thejobsapi-com/hosts/thejobsapi-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/thejobsapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thejobsapi-com/vendors/thejobsapi-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/thejobsapi-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/thejobsapi-com/packages/thejobsapi-com-packages.yml
  title: ''
  type: SDKs
  url: packages/thejobsapi-com-packages.yml
- group: build
  href: https://artifacts.apis.io/thejobsapi-com/packages/thejobsapi-com-packages.yml
  title: ''
  type: Packages
  url: packages/thejobsapi-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thejobsapi.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://thejobsapi.com/status
- group: auth
  title: ''
  type: Security
  url: https://thejobsapi.com/security
- group: start
  title: ''
  type: Sandbox
  url: https://thejobsapi.com/dashboard/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thejobsapi.com/privacy
- group: start
  title: ''
  type: Login
  url: https://thejobsapi.com/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://thejobsapi.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thejobsapi
- group: auth
  href: https://artifacts.apis.io/thejobsapi-com/security/thejobsapi-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/thejobsapi-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/thejobsapi-com/security/thejobsapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thejobsapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thejobsapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://thejobsapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://thejobsapi.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://thejobsapi.com/pricing
created: '2026-12-23'
description: The Jobs API provides a searchable, structured job posting feed from employer career sites across the United States, Canada, the United Kingdom, Australia, and Germany. Developers can query job listings, retrieve detailed information, and receive change feeds for new, updated, or expired positions. The service supports free trials and tiered pricing, enabling integration into job boards, search apps, and AI products.
image: https://thejobsapi.com/og.png
json_schemas:
- name: Job
  property_count: 61
  slug: thejobsapi-com-job
- name: LinkedInCompanyProfile
  property_count: 14
  slug: thejobsapi-com-linked-in-company-profile
- name: ModifiedJob
  property_count: 63
  slug: thejobsapi-com-modified-job
- name: OrganizationProfile
  property_count: 19
  slug: thejobsapi-com-organization-profile
- name: Organization
  property_count: 4
  slug: thejobsapi-com-organization
- name: OrganizationSummary
  property_count: 14
  slug: thejobsapi-com-organization-summary
jsonld:
- class_count: 9
  name: Thejobsapi Com Context
  property_count: 160
  slug: thejobsapi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.thejobsapi.com requiring an API key.
  name: The Jobs API MCP Server
  slug: thejobsapi-com-mcp-yml
modified: '2026-12-23'
name: The Jobs API
nav: Providers
network: true
overview: 'The Jobs API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Feeds API, Organizations API, and Search API. Tagged areas include Company, Job, Employment, and Data.


  The The Jobs API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  The Jobs API''s developer surface includes changelog, authentication, sandbox, documentation, API reference, pricing, and 26 more developer resources.'
plans:
- name: The Jobs API Plans Pricing
  plan_count: 6
  slug: thejobsapi-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: The Jobs API API Rules
  rule_count: 54
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 5
  slug: thejobsapi-com-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 18.8
      score: 30.0
      weight: 0.15
    base: 55.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.55
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 70.8
    developer_ergonomics: 41.9
    discoverability: 66.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: The Jobs API Authentication
  slug: thejobsapi-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: The Jobs API Domain Security
  slug: thejobsapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: The Jobs API Trust Center
  slug: thejobsapi-com-trust-center
  summary_line: GDPR
slug: thejobsapi-com
tags:
- Company
- Job
- Employment
- Data
website: https://thejobsapi.com
---
