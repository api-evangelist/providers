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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: platform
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Library of Alexandria Agentic Access
  operation_count: 28
  slug: library-of-alexandria-com-agentic-access
  summary_line: 28 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.libraryofalexandria.com
  baseurl_source: declared
  description: Find a book and read its facts.
  name: Library of Alexandria Catalogue API
  slug: library-of-alexandria-com-catalogue-api
- baseURL: https://api.libraryofalexandria.com
  baseurl_source: declared
  description: The free shelf and its chapters.
  name: Library of Alexandria Free Shelf API
  slug: library-of-alexandria-com-free-shelf-api
- baseURL: https://api.libraryofalexandria.com
  baseurl_source: declared
  description: Other operations.
  name: Library of Alexandria Other API
  slug: library-of-alexandria-com-other-api
- baseURL: https://api.libraryofalexandria.com
  baseurl_source: declared
  description: Print editions of a book.
  name: Library of Alexandria Print API
  slug: library-of-alexandria-com-print-api
- baseURL: https://api.libraryofalexandria.com
  baseurl_source: declared
  description: About the publisher.
  name: Library of Alexandria Publisher API
  slug: library-of-alexandria-com-publisher-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/library-of-alexandria-com/agentic-access/library-of-alexandria-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/library-of-alexandria-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/library-of-alexandria-com/rules/library-of-alexandria-com-rules.yml
  title: ''
  type: Spectral
  url: rules/library-of-alexandria-com-rules.yml
- group: design
  href: https://artifacts.apis.io/library-of-alexandria-com/json-ld/library-of-alexandria-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/library-of-alexandria-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/library-of-alexandria-com/vocabulary/library-of-alexandria-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/library-of-alexandria-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/library-of-alexandria-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/library-of-alexandria-com/data-model/library-of-alexandria-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/library-of-alexandria-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/library-of-alexandria-com/errors/library-of-alexandria-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/library-of-alexandria-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/library-of-alexandria-com/conformance/library-of-alexandria-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/library-of-alexandria-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/library-of-alexandria-com/llms/library-of-alexandria-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/library-of-alexandria-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/library-of-alexandria-com/well-known/library-of-alexandria-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/library-of-alexandria-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/library-of-alexandria-com/hosts/library-of-alexandria-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/library-of-alexandria-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/library-of-alexandria-com/vendors/library-of-alexandria-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/library-of-alexandria-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://libraryofalexandria.com/pages/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://libraryofalexandria.com/pages/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://libraryofalexandria.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://libraryofalexandria.com/pages/press
- group: auth
  href: https://artifacts.apis.io/library-of-alexandria-com/security/library-of-alexandria-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/library-of-alexandria-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://libraryofalexandria.com
- group: docs
  title: ''
  type: Documentation
  url: https://libraryofalexandria.com/pages/developers
created: '2026-12-10'
description: Library of Alexandria offers a vast catalogue of classic works, 15‑minute summaries, and print editions available at cost. The platform provides free shelf access and print editions, exposing nineteen public read‑only tools for programs, assistants, and models to integrate classic literature and summaries into applications.
image: https://cdn.shopify.com/s/files/1/1027/9442/8764/files/loa-share-home-en-22278933.jpg?v=1792674632
json_schemas:
- name: BrowseCollectionResponse
  property_count: 3
  slug: library-of-alexandria-com-browse-collection-response
- name: CreateCustomPrintOrderResponse
  property_count: 3
  slug: library-of-alexandria-com-create-custom-print-order-response
- name: GetChapterSummaryResponse
  property_count: 3
  slug: library-of-alexandria-com-get-chapter-summary-response
- name: GetCoverUploadLinkResponse
  property_count: 3
  slug: library-of-alexandria-com-get-cover-upload-link-response
- name: GetPublisherInfoResponse
  property_count: 3
  slug: library-of-alexandria-com-get-publisher-info-response
- name: RecommendClassicsResponse
  property_count: 3
  slug: library-of-alexandria-com-recommend-classics-response
jsonld:
- class_count: 39
  name: Library Of Alexandria Com Context
  property_count: 70
  slug: library-of-alexandria-com-context
layout: provider
modified: '2026-12-10'
name: Library of Alexandria
nav: Providers
network: true
overview: 'Library of Alexandria publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Catalogue API, Free Shelf API, Other API, and 2 more. Tagged areas include Library, Books, Summary, Print, and Open Data.


  The Library of Alexandria catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Library of Alexandria''s developer surface includes support, documentation, and 17 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Library of Alexandria API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: library-of-alexandria-com-rules
score:
  band: thin
  composite: 34.1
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
    base: 35.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.12
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 71.5
    developer_ergonomics: 15.7
    discoverability: 85.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: derived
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
security:
- kind: domain-security
  name: Library of Alexandria Domain Security
  slug: library-of-alexandria-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: library-of-alexandria-com-catalogue-retrieve-book
  slug: library-of-alexandria-com-catalogue-retrieve-book
  url: https://artifacts.apis.io/library-of-alexandria-com/skills/library-of-alexandria-com-catalogue-retrieve-book.md
- name: library-of-alexandria-com-free-shelf-task
  slug: library-of-alexandria-com-free-shelf-task
  url: https://artifacts.apis.io/library-of-alexandria-com/skills/library-of-alexandria-com-free-shelf-task.md
slug: library-of-alexandria-com
tags:
- Library
- Books
- Summary
- Print
- Open Data
website: https://libraryofalexandria.com
---
