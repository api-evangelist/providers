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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: DOAJ Agentic Access
  operation_count: 17
  slug: doaj-agentic-access
  summary_line: 17 operations · 10 acting
api_count: 1
apis:
- description: DOAJ provides a REST API for accessing journal and article metadata.
  name: DOAJ API
  slug: doaj-api
- baseURL: https://doaj.org/api/v4
  baseurl_source: declared
  description: The Bulk API API from DOAJ — 3 operation(s) for bulk api.
  name: DOAJ Bulk API
  slug: doaj-bulk-api-api
- baseURL: https://doaj.org/api/v4
  baseurl_source: declared
  description: The CRUD Applications API from DOAJ — 2 operation(s) for crud applications.
  name: DOAJ CRUD Applications API
  slug: doaj-crud-applications-api
- baseURL: https://doaj.org/api/v4
  baseurl_source: declared
  description: The CRUD Articles API from DOAJ — 2 operation(s) for crud articles.
  name: DOAJ CRUD Articles API
  slug: doaj-crud-articles-api
- baseURL: https://doaj.org/api/v4
  baseurl_source: declared
  description: The CRUD Journals API from DOAJ — 1 operation(s) for crud journals.
  name: DOAJ CRUD Journals API
  slug: doaj-crud-journals-api
- baseURL: https://doaj.org/api/v4
  baseurl_source: declared
  description: The Search API from DOAJ — 3 operation(s) for search.
  name: DOAJ Search API
  slug: doaj-search-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/doaj/capabilities/doaj-capability-edges.yml
  title: DOAJ Business Capability Map
  type: CapabilityMap
  url: capabilities/doaj-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/doaj/agentic-access/doaj-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/doaj-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/doaj/rules/doaj-rules.yml
  title: ''
  type: Spectral
  url: rules/doaj-rules.yml
- group: design
  href: https://artifacts.apis.io/doaj/errors/doaj-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/doaj-problem-types.yml
- group: design
  href: https://artifacts.apis.io/doaj/conformance/doaj-conformance.yml
  title: ''
  type: Conformance
  url: conformance/doaj-conformance.yml
- group: other
  href: https://artifacts.apis.io/doaj/hosts/doaj-hosts.yml
  title: ''
  type: Hosts
  url: hosts/doaj-hosts.yml
- group: other
  href: https://artifacts.apis.io/doaj/vendors/doaj-vendors.yml
  title: ''
  type: Vendors
  url: vendors/doaj-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DOAJ
- group: auth
  href: https://artifacts.apis.io/doaj/security/doaj-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doaj-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://doaj.org
- group: docs
  title: ''
  type: APIReference
  url: https://doaj.org/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://doaj.org/docs/api/
- group: operate
  title: ''
  type: Support
  url: https://doaj.org/support/
- group: company
  title: ''
  type: Blog
  url: https://blog.doaj.org
- group: commercial
  title: ''
  type: TermsOfService
  url: https://doaj.org/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://doaj.org/privacy/
- group: start
  title: ''
  type: SignUp
  url: https://doaj.org/apply/
- group: commercial
  href: https://artifacts.apis.io/doaj/terms/doaj-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/doaj-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/doaj/privacy/doaj-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/doaj-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/doaj/data-license/doaj-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/doaj-data-license.yml
created: '2026-10-14'
description: The Directory of Open Access Journals (DOAJ) provides a searchable database of peer‑reviewed open access journals and articles, offering free access to scholarly content, metadata, and APIs for developers. It supports publishers, libraries, funders, and researchers by promoting transparency, best practices, and open science. DOAJ also offers premium services, tools for journal evaluation, and a commitment to preserving open scholarly communication.
layout: provider
modified: '2026-10-14'
name: DOAJ
nav: Providers
network: true
overview: 'DOAJ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Bulk API, CRUD Applications API, CRUD Articles API, and 3 more. Tagged areas include Open Access, Journals, Scholarly Publishing, and Metadata.


  The DOAJ catalog on APIs.io includes 1 Spectral governance ruleset.


  DOAJ''s developer surface includes API reference, getting-started guide, support, engineering blog, signup flow, and 15 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: DOAJ API Rules
  rule_count: 8
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 1
  slug: doaj-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 18.4
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.55
  coverage:
    artifact_dirs: 20
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 48.4
    developer_ergonomics: 25.6
    discoverability: 53.6
    operational_transparency: 4.8
  previous_composite: 31.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/doaj/doaj-2026-11-03T130833.png
security:
- kind: domain-security
  name: DOAJ Domain Security
  slug: doaj-domain-security
  summary_line: TLSv1.3
slug: doaj
tags:
- Open Access
- Journals
- Scholarly Publishing
- Metadata
website: https://doaj.org
---
