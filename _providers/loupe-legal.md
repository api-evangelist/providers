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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Loupe Agentic Access
  operation_count: 3
  slug: loupe-legal-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://loupe.legal
  baseurl_source: declared
  description: The Cite API from Loupe — 1 operation(s) for cite.
  name: Loupe Cite API
  slug: loupe-legal-cite-api
- baseURL: https://loupe.legal
  baseurl_source: declared
  description: The Coverage API from Loupe — 1 operation(s) for coverage.
  name: Loupe Coverage API
  slug: loupe-legal-coverage-api
- baseURL: https://loupe.legal
  baseurl_source: declared
  description: The Search API from Loupe — 1 operation(s) for search.
  name: Loupe Search API
  slug: loupe-legal-search-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/loupe-legal/agentic-access/loupe-legal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/loupe-legal-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/loupe-legal/rules/loupe-legal-rules.yml
  title: ''
  type: Spectral
  url: rules/loupe-legal-rules.yml
- group: design
  href: https://artifacts.apis.io/loupe-legal/json-ld/loupe-legal-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/loupe-legal-context.jsonld
- group: design
  href: https://artifacts.apis.io/loupe-legal/vocabulary/loupe-legal-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/loupe-legal-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/loupe-legal/data-model/loupe-legal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/loupe-legal-data-model.yml
- group: design
  href: https://artifacts.apis.io/loupe-legal/errors/loupe-legal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/loupe-legal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/loupe-legal/conformance/loupe-legal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loupe-legal-conformance.yml
- group: agent
  href: https://artifacts.apis.io/loupe-legal/llms/loupe-legal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loupe-legal-llms.txt
- group: auth
  href: https://artifacts.apis.io/loupe-legal/well-known/loupe-legal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/loupe-legal-security.txt
- group: agent
  href: https://artifacts.apis.io/loupe-legal/well-known/loupe-legal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loupe-legal-well-known.yml
- group: other
  href: https://artifacts.apis.io/loupe-legal/hosts/loupe-legal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loupe-legal-hosts.yml
- group: other
  href: https://artifacts.apis.io/loupe-legal/vendors/loupe-legal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loupe-legal-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://loupe.legal/security
- group: docs
  title: ''
  type: Documentation
  url: https://loupe.legal/guides
- group: docs
  title: ''
  type: APIReference
  url: https://loupe.legal/llms.txt
- group: auth
  href: https://artifacts.apis.io/loupe-legal/security/loupe-legal-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/loupe-legal-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/loupe-legal/security/loupe-legal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loupe-legal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loupe.legal/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loupe.legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loupe.legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://loupe.legal/support
created: '2026-11-17'
description: Loupe provides an AI‑powered legal citation checking service for U.S. court filings. It verifies case, statute, regulation and link citations against public records, offering free checks during testing and paid plans for professional use. The platform integrates with Claude and ChatGPT, allowing users to submit filings and receive detailed citation accuracy reports, supporting lawyers, law firms, and courts in ensuring correct legal references.
image: https://loupe.legal/assets/icon-300.png
json_schemas:
- name: CiteAnswer
  property_count: 5
  slug: loupe-legal-cite-answer
- name: SearchAnswer
  property_count: 4
  slug: loupe-legal-search-answer
jsonld:
- class_count: 3
  name: Loupe Legal Context
  property_count: 18
  slug: loupe-legal-context
layout: provider
modified: '2026-11-17'
name: Loupe
nav: Providers
network: true
overview: 'Loupe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Cite API, Coverage API, and Search API. Tagged areas include Legal, Citations, Artificial Intelligence, Court-Filing, and Software-as-a-Service.


  The Loupe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Loupe''s developer surface includes documentation, API reference, support, and 18 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Loupe API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: loupe-legal-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 39.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.64
  coverage:
    artifact_dirs: 19
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 43.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 64.1
    developer_ergonomics: 20.9
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/loupe-legal/loupe-legal-2026-12-08T225402.png
security:
- kind: domain-security
  name: Loupe Domain Security
  slug: loupe-legal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Loupe Vulnerability Disclosure
  slug: loupe-legal-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: loupe-legal
tags:
- Legal
- Citations
- Artificial Intelligence
- Court-Filing
- Software-as-a-Service
website: https://loupe.legal/
---
