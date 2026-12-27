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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: OpenAffiliate Agentic Access
  operation_count: 3
  slug: openaffiliate-dev-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://openaffiliate.dev
  baseurl_source: declared
  description: The Programs API from OpenAffiliate — 2 operation(s) for programs.
  name: OpenAffiliate Programs API
  slug: openaffiliate-dev-programs-api
- baseURL: https://openaffiliate.dev
  baseurl_source: declared
  description: The Submissions API from OpenAffiliate — 1 operation(s) for submissions.
  name: OpenAffiliate Submissions API
  slug: openaffiliate-dev-submissions-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/openaffiliate-dev/vocabulary/openaffiliate-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openaffiliate-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/openaffiliate-dev/data-model/openaffiliate-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openaffiliate-dev-data-model.yml
- group: agent
  href: https://artifacts.apis.io/openaffiliate-dev/agentic-access/openaffiliate-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openaffiliate-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/openaffiliate-dev/rules/openaffiliate-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/openaffiliate-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/openaffiliate-dev/errors/openaffiliate-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openaffiliate-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openaffiliate-dev/conformance/openaffiliate-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openaffiliate-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openaffiliate-dev/llms/openaffiliate-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openaffiliate-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/openaffiliate-dev/well-known/openaffiliate-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openaffiliate-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/openaffiliate-dev/hosts/openaffiliate-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openaffiliate-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/openaffiliate-dev/vendors/openaffiliate-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openaffiliate-dev-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://openaffiliate.dev/categories/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://openaffiliate.dev/changelog
- group: auth
  href: https://artifacts.apis.io/openaffiliate-dev/security/openaffiliate-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openaffiliate-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openaffiliate.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://openaffiliate.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://openaffiliate.dev/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://openaffiliate.dev/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://openaffiliate.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Affitor
- group: operate
  title: ''
  type: Support
  url: https://openaffiliate.dev/about
created: '2026-11-19'
description: OpenAffiliate provides an open affiliate program directory and database, listing over 1,400 affiliate programs with verified terms, rankings, and detailed program information. The platform offers a searchable catalog, network listings, category filters, and a public API for developers to integrate program data into their applications. Maintained by Affitor, the service is open source under the MIT license and aims to help marketers and developers discover and promote affiliate opportunities efficiently.
image: https://openaffiliate.dev/opengraph-image?a9fef6b67a801656
json_schemas:
- name: Program
  property_count: 0
  slug: openaffiliate-dev-program
- name: ProgramSearch
  property_count: 0
  slug: openaffiliate-dev-program-search
- name: SubmissionRequest
  property_count: 0
  slug: openaffiliate-dev-submission-request
- name: SubmissionResponse
  property_count: 0
  slug: openaffiliate-dev-submission-response
layout: provider
modified: '2026-11-19'
name: OpenAffiliate
nav: Providers
network: true
overview: 'OpenAffiliate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Programs API and Submissions API. Tagged areas include Affiliates, Marketing, Directory, and Open Source.


  The OpenAffiliate catalog on APIs.io includes 1 Spectral governance ruleset.


  OpenAffiliate''s developer surface includes changelog, documentation, API reference, getting-started guide, engineering blog, support, and 14 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: OpenAffiliate API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: openaffiliate-dev-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.66
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 56.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: OpenAffiliate Domain Security
  slug: openaffiliate-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openaffiliate-dev
tags:
- Affiliates
- Marketing
- Directory
- Open Source
website: https://openaffiliate.dev/
---
