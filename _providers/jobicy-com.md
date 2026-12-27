---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Jobicy Agentic Access
  operation_count: 2
  slug: jobicy-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://jobicy.com
  baseurl_source: declared
  description: Job listings and filter taxonomies.
  name: Jobicy Remote Jobs API
  slug: jobicy-com-remote-jobs-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/jobicy-com/agentic-access/jobicy-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jobicy-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/jobicy-com/rules/jobicy-com-rules.yml
  title: ''
  type: Spectral
  url: rules/jobicy-com-rules.yml
- group: design
  href: https://artifacts.apis.io/jobicy-com/json-ld/jobicy-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jobicy-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/jobicy-com/vocabulary/jobicy-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jobicy-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jobicy-com/data-model/jobicy-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jobicy-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/jobicy-com/errors/jobicy-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jobicy-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jobicy-com/conformance/jobicy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jobicy-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/jobicy-com/hosts/jobicy-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/jobicy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jobicy-com/vendors/jobicy-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/jobicy-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/jobicy-com/packages/jobicy-com-packages.yml
  title: ''
  type: SDKs
  url: packages/jobicy-com-packages.yml
- group: build
  href: https://artifacts.apis.io/jobicy-com/packages/jobicy-com-packages.yml
  title: ''
  type: Packages
  url: packages/jobicy-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jobicy.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://jobicy.com/tools/help-center
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jobicy.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://jobicy.com/pricing
- group: other
  title: ''
  type: Leadership
  url: https://jobicy.com/categories/management
- group: company
  title: ''
  type: Blog
  url: https://jobicy.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://jobicy.com/jobs/156022-mid-market-onboarding-coach
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Jobicy
- group: auth
  href: https://artifacts.apis.io/jobicy-com/authentication/jobicy-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jobicy-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/jobicy-com/security/jobicy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobicy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jobicy.com
- group: docs
  title: ''
  type: Documentation
  url: https://jobicy.com/jobs-rss-feed
created: '2026-12-22'
description: Jobicy provides a public REST API delivering remote job listings without requiring an API key or account. The API supports pagination, filtering by location, category, keywords, experience level, employment type, and employer, and offers both JSON and RSS feeds. It also includes an MCP server for tool integration and a WordPress widget. Documentation and a live API playground are available at jobicy.com/jobs-rss-feed.
image: https://jobicy.com/data/elements/img/og.png
json_schemas:
- name: IndustriesResponse
  property_count: 2
  slug: jobicy-com-industries-response
- name: JobStatusesResponse
  property_count: 7
  slug: jobicy-com-job-statuses-response
- name: JobsResponse
  property_count: 13
  slug: jobicy-com-jobs-response
- name: LevelsResponse
  property_count: 2
  slug: jobicy-com-levels-response
- name: LocationsResponse
  property_count: 2
  slug: jobicy-com-locations-response
- name: TypesResponse
  property_count: 2
  slug: jobicy-com-types-response
jsonld:
- class_count: 14
  name: Jobicy Com Context
  property_count: 64
  slug: jobicy-com-context
layout: provider
modified: '2026-12-22'
name: Jobicy
nav: Providers
network: true
overview: 'Jobicy publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Remote Jobs API. Tagged areas include Company.


  The Jobicy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Jobicy''s developer surface includes support, pricing, engineering blog, getting-started guide, authentication, documentation, and 17 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Jobicy API Rules
  rule_count: 64
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 2
  slug: jobicy-com-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 42.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.96
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 77.5
    developer_ergonomics: 46.5
    discoverability: 58.9
    operational_transparency: 4.8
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
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Jobicy Authentication
  slug: jobicy-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Jobicy Domain Security
  slug: jobicy-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: jobicy-com
tags:
- Company
website: https://jobicy.com
---
