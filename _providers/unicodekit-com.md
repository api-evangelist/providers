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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: UnicodeKit Agentic Access
  operation_count: 9
  slug: unicodekit-com-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- baseURL: https://unicodekit.com
  baseurl_source: declared
  description: The Blocks API from UnicodeKit, for blocks.
  name: UnicodeKit Blocks API
  slug: unicodekit-com-blocks-api
- baseURL: https://unicodekit.com
  baseurl_source: declared
  description: The Characters API from UnicodeKit, for characters.
  name: UnicodeKit Characters API
  slug: unicodekit-com-characters-api
- baseURL: https://unicodekit.com
  baseurl_source: declared
  description: The Collections API from UnicodeKit, for collections.
  name: UnicodeKit Collections API
  slug: unicodekit-com-collections-api
- baseURL: https://unicodekit.com
  baseurl_source: declared
  description: The Emoji API from UnicodeKit, for emoji.
  name: UnicodeKit Emoji API
  slug: unicodekit-com-emoji-api
- baseURL: https://unicodekit.com
  baseurl_source: declared
  description: The Random API from UnicodeKit, for random.
  name: UnicodeKit Random API
  slug: unicodekit-com-random-api
- baseURL: https://unicodekit.com
  baseurl_source: declared
  description: The Related API from UnicodeKit, for related.
  name: UnicodeKit Related API
  slug: unicodekit-com-related-api
- baseURL: https://unicodekit.com
  baseurl_source: declared
  description: The Scripts API from UnicodeKit, for scripts.
  name: UnicodeKit Scripts API
  slug: unicodekit-com-scripts-api
- baseURL: https://unicodekit.com
  baseurl_source: declared
  description: The Search API from UnicodeKit, for search.
  name: UnicodeKit Search API
  slug: unicodekit-com-search-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/unicodekit-com/capabilities/unicodekit-com-capability-edges.yml
  title: UnicodeKit Business Capability Map
  type: CapabilityMap
  url: capabilities/unicodekit-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/unicodekit-com/agentic-access/unicodekit-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unicodekit-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/unicodekit-com/rules/unicodekit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/unicodekit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/unicodekit-com/json-ld/unicodekit-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unicodekit-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/unicodekit-com/vocabulary/unicodekit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unicodekit-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/unicodekit-com/data-model/unicodekit-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unicodekit-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/unicodekit-com/errors/unicodekit-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unicodekit-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unicodekit-com/conformance/unicodekit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unicodekit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/unicodekit-com/llms/unicodekit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unicodekit-com-llms.txt
- group: other
  href: https://artifacts.apis.io/unicodekit-com/hosts/unicodekit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unicodekit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/unicodekit-com/vendors/unicodekit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unicodekit-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/unicodekit-com/security/unicodekit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unicodekit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unicodekit.com/
created: '2026-11-27'
description: UnicodeKit provides an online tool to browse, search, and copy Unicode characters, symbols, arrows, emojis, and text utilities. Users can find characters by name, codepoint, or meaning, and obtain their HTML entity, CSS escape, and UTF-8 byte representations, facilitating easy integration into web projects and documents. The service offers a simple interface with collections and blocks for quick access to the full Unicode repertoire.
image: https://unicodekit.com/opengraph-image.png?opengraph-image.0wgznwrw30l2w.png
json_schemas:
- name: Character
  property_count: 28
  slug: unicodekit-com-character
- name: CharacterSummary
  property_count: 19
  slug: unicodekit-com-character-summary
- name: Emoji
  property_count: 7
  slug: unicodekit-com-emoji
- name: Facet
  property_count: 3
  slug: unicodekit-com-facet
- name: Meta
  property_count: 1
  slug: unicodekit-com-meta
- name: Page
  property_count: 2
  slug: unicodekit-com-page
jsonld:
- class_count: 6
  name: Unicodekit Com Context
  property_count: 30
  slug: unicodekit-com-context
layout: provider
modified: '2026-11-27'
name: UnicodeKit
nav: Providers
network: true
overview: 'UnicodeKit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Blocks API, Characters API, Collections API, and 5 more. Tagged areas include Unicode, Symbols, Emojis, Text Tools, and Developer Resources.


  The UnicodeKit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: UnicodeKit API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: unicodekit-com-rules
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 26.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.78
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 64.2
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: UnicodeKit Domain Security
  slug: unicodekit-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: unicodekit-com
tags:
- Unicode
- Symbols
- Emojis
- Text Tools
- Developer Resources
website: https://unicodekit.com/
---
