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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 68.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: isbn.io Agentic Access
  operation_count: 10
  slug: isbn-io-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- description: Remote MCP server over Streamable HTTP (stateless) with two read-only tools, search_books and lookup_isbn; tools/list is open, tool calls need a free isbn.io account via OAuth 2.1 with PKCE and dynami
  name: isbn.io MCP Server
  slug: isbn-io-mcp-server
- baseURL: https://isbn.io
  baseurl_source: declared
  description: The Bookland EAN-13.
  name: isbn.io Barcode API
  slug: isbn-io-barcode-api
- baseURL: https://isbn.io
  baseurl_source: declared
  description: BibTeX and RIS.
  name: isbn.io Citations API
  slug: isbn-io-citations-api
- baseURL: https://isbn.io
  baseurl_source: declared
  description: The data as files, each month, for Bulk and Research keys.
  name: isbn.io Downloads API
  slug: isbn-io-downloads-api
- baseURL: https://isbn.io
  baseurl_source: declared
  description: An ISBN checked and hyphenated, with its edition, its work and its links.
  name: isbn.io Records API
  slug: isbn-io-records-api
- baseURL: https://isbn.io
  baseurl_source: declared
  description: Books by words of a title or an author's name.
  name: isbn.io Search API
  slug: isbn-io-search-api
artifact_total: 20
common:
- group: build
  href: https://artifacts.apis.io/isbn-io/integrations/isbn-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/isbn-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/isbn-io/agentic-access/isbn-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/isbn-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/isbn-io/rate-limits/isbn-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/isbn-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/isbn-io/plans/isbn-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/isbn-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/isbn-io/rules/isbn-io-rules.yml
  title: ''
  type: Spectral
  url: rules/isbn-io-rules.yml
- group: design
  href: https://artifacts.apis.io/isbn-io/json-ld/isbn-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/isbn-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/isbn-io/vocabulary/isbn-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/isbn-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/isbn-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/isbn-io/data-model/isbn-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/isbn-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/isbn-io/conventions/isbn-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/isbn-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/isbn-io/lifecycle/isbn-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/isbn-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/isbn-io/errors/isbn-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/isbn-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/isbn-io/conformance/isbn-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/isbn-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/isbn-io/llms/isbn-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/isbn-io-llms.txt
- group: build
  href: https://artifacts.apis.io/isbn-io/mcp/isbn-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/isbn-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/isbn-io/well-known/isbn-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/isbn-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/isbn-io/hosts/isbn-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/isbn-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/isbn-io/vendors/isbn-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/isbn-io-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://isbn.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/isbn-io/authentication/isbn-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/isbn-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://isbn.io/
- group: auth
  href: https://artifacts.apis.io/isbn-io/security/isbn-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/isbn-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://isbn.io/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://isbn.io/api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lineofflight
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/lineofflight/isbn
- group: commercial
  title: ''
  type: Pricing
  url: https://isbn.io/pricing
- group: start
  title: ''
  type: Login
  url: https://isbn.io/account
- group: company
  title: ''
  type: Newsroom
  url: https://isbn.io/press
- group: commercial
  title: ''
  type: TermsOfService
  url: https://isbn.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://isbn.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://isbn.io/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://isbn.io/privacy
created: '2026-12-25'
description: isbn.io is an open ISBN database run by Line of Flight B.V. (Amsterdam, the Netherlands), built from national, university and bibliographic catalogues worldwide. Every ISBN is checked and hyphenated by the International ISBN Agency's current ranges and joined to a reconciled edition record with per-field provenance, confidence, citations (BibTeX, RIS, CSL-JSON) and an EAN-13 barcode. Single-ISBN lookups are free and keyless over a GET-only JSON API; a free key unlocks search, paid plans add batch lookup and monthly dataset downloads, and a remote MCP server lets AI assistants look books up.
image: https://isbn.io/static/og.jpg
json_schemas:
- name: BookFound
  property_count: 9
  slug: isbn-io-book-found
- name: LookupItem
  property_count: 0
  slug: isbn-io-lookup-item
- name: Record
  property_count: 12
  slug: isbn-io-record
jsonld:
- class_count: 22
  name: Isbn Io Context
  property_count: 142
  slug: isbn-io-context
layout: provider
mcp_servers:
- description: ''
  name: isbn.io MCP Server
  slug: mcp
modified: '2026-12-25'
name: isbn.io
nav: Providers
network: true
overview: 'isbn.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Barcode API, Citations API, Downloads API, and 3 more. Tagged areas include Books, ISBN, Bibliographic Data, Library, and Metadata.


  The isbn.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  isbn.io''s developer surface includes API reference, authentication, documentation, pricing, support, and 28 more developer resources.'
plans:
- name: isbn.io Plans Pricing
  plan_count: 4
  slug: isbn-io-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 4
  name: isbn.io Rate Limits
  slug: isbn-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: isbn.io API Rules
  rule_count: 69
  severity_counts:
    error: 63
    hint: 0
    info: 2
    warn: 4
  slug: isbn-io-rules
score:
  band: strong
  composite: 57.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.77
      facet: regulatory
      mean: 18.4
      score: 23.5
      weight: 0.15
    base: 56.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.06
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 82.4
    developer_ergonomics: 43.6
    discoverability: 76.7
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: isbn.io Authentication
  slug: isbn-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: isbn.io Domain Security
  slug: isbn-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: cite-a-book
  slug: isbn-io-cite-a-book
  url: https://artifacts.apis.io/isbn-io/skills/isbn-io-cite-a-book.md
- name: find-a-book-by-title-or-author
  slug: isbn-io-find-a-book-by-title-or-author
  url: https://artifacts.apis.io/isbn-io/skills/isbn-io-find-a-book-by-title-or-author.md
- name: look-up-an-isbn
  slug: isbn-io-look-up-an-isbn
  url: https://artifacts.apis.io/isbn-io/skills/isbn-io-look-up-an-isbn.md
slug: isbn-io
tags:
- Books
- ISBN
- Bibliographic Data
- Library
- Metadata
- Open Data
- Citations
- MCP
website: https://isbn.io/
---
