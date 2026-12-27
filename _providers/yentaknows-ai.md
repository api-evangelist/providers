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
    consent_identity: signal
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Yenta Agentic Access
  operation_count: 9
  slug: yentaknows-ai-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- baseURL: https://mcp.yentaknows.ai
  baseurl_source: declared
  description: The Public API from Yenta — 9 operation(s) for public.
  name: Yenta Public API
  slug: yentaknows-ai-public-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/yentaknows-ai/capabilities/yentaknows-ai-capability-edges.yml
  title: Yenta Business Capability Map
  type: CapabilityMap
  url: capabilities/yentaknows-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/yentaknows-ai/agentic-access/yentaknows-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yentaknows-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/yentaknows-ai/rules/yentaknows-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/yentaknows-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/yentaknows-ai/json-ld/yentaknows-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/yentaknows-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/yentaknows-ai/vocabulary/yentaknows-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/yentaknows-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/yentaknows-ai/data-model/yentaknows-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/yentaknows-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/yentaknows-ai/security/yentaknows-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/yentaknows-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/yentaknows-ai/errors/yentaknows-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/yentaknows-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/yentaknows-ai/conformance/yentaknows-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yentaknows-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/yentaknows-ai/llms/yentaknows-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yentaknows-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/yentaknows-ai/well-known/yentaknows-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yentaknows-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/yentaknows-ai/well-known/yentaknows-ai-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yentaknows-ai-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/yentaknows-ai/well-known/yentaknows-ai-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yentaknows-ai-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/yentaknows-ai/well-known/yentaknows-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yentaknows-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/yentaknows-ai/hosts/yentaknows-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yentaknows-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/yentaknows-ai/vendors/yentaknows-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yentaknows-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dev.yentaknows.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dev.yentaknows.ai/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://dev.yentaknows.ai/
- group: auth
  href: https://artifacts.apis.io/yentaknows-ai/security/yentaknows-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yentaknows-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/yentaknows-ai/security/yentaknows-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yentaknows-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yentaknows.ai/
created: '2026-11-28'
description: Yenta provides a hospitality intelligence hub that helps businesses analyze guest data, manage reputation, and optimize market positioning. The platform offers analytics dashboards, predictive insights, and tools for improving guest experiences, enabling hotels and hospitality operators to make data‑driven decisions and stay competitive in a dynamic industry.
image: https://partners.yentaknows.ai/og-image.png
json_schemas:
- name: Destination
  property_count: 10
  slug: yentaknows-ai-destination
- name: FacetVocabulary
  property_count: 12
  slug: yentaknows-ai-facet-vocabulary
- name: MenuMatch
  property_count: 15
  slug: yentaknows-ai-menu-match
- name: SearchResult
  property_count: 1
  slug: yentaknows-ai-search-result
- name: Source
  property_count: 5
  slug: yentaknows-ai-source
- name: Venue
  property_count: 34
  slug: yentaknows-ai-venue
jsonld:
- class_count: 11
  name: Yentaknows Ai Context
  property_count: 74
  slug: yentaknows-ai-context
layout: provider
modified: '2026-11-28'
name: Yenta
nav: Providers
network: true
overview: 'Yenta publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Company, Hospitality, Analytics, Artificial Intelligence, and Guest Experience.


  The Yenta catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Yenta''s developer surface includes API reference and 21 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Yenta API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 2
  slug: yentaknows-ai-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 15.1
      score: 21.6
      weight: 0.15
    base: 37.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.48
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 7.0
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.5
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
    score: 21.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Yenta Domain Security
  slug: yentaknows-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Yenta Vulnerability Disclosure
  slug: yentaknows-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: yentaknows-ai
tags:
- Company
- Hospitality
- Analytics
- Artificial Intelligence
- Guest Experience
website: https://yentaknows.ai/
---
