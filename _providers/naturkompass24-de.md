---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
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
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    ratelimit_headers_declared: partial
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Naturkompass24 Agentic Access
  operation_count: 23
  slug: naturkompass24-de-agentic-access
  summary_line: 23 operations
api_count: 2
apis:
- description: 'Public, read-only remote MCP server (streamable HTTP, no key) over the Naturkompass24 register: search, therapies, insurers, reimbursement, comparison, evidence, medicinal plants, changes, bonus progr'
  name: Naturkompass24 MCP Server
  slug: naturkompass24-de-mcp
- baseURL: https://api.naturkompass24.de
  baseurl_source: declared
  description: The Änderungen API from Naturkompass24, for änderungen.
  name: Naturkompass24 Änderungen API
  slug: naturkompass24-de-anderungen-api
- baseURL: https://api.naturkompass24.de
  baseurl_source: declared
  description: The Arzneipflanzen API from Naturkompass24, for arzneipflanzen.
  name: Naturkompass24 Arzneipflanzen API
  slug: naturkompass24-de-arzneipflanzen-api
- baseURL: https://api.naturkompass24.de
  baseurl_source: declared
  description: The Bonus API from Naturkompass24, for bonus.
  name: Naturkompass24 Bonus API
  slug: naturkompass24-de-bonus-api
- baseURL: https://api.naturkompass24.de
  baseurl_source: declared
  description: The Erstattung API from Naturkompass24, for erstattung.
  name: Naturkompass24 Erstattung API
  slug: naturkompass24-de-erstattung-api
- baseURL: https://api.naturkompass24.de
  baseurl_source: declared
  description: The Evidenz API from Naturkompass24, for evidenz.
  name: Naturkompass24 Evidenz API
  slug: naturkompass24-de-evidenz-api
- baseURL: https://api.naturkompass24.de
  baseurl_source: declared
  description: The Kassen API from Naturkompass24, for kassen.
  name: Naturkompass24 Kassen API
  slug: naturkompass24-de-kassen-api
- baseURL: https://api.naturkompass24.de
  baseurl_source: declared
  description: The Quellen API from Naturkompass24, for quellen.
  name: Naturkompass24 Quellen API
  slug: naturkompass24-de-quellen-api
- baseURL: https://api.naturkompass24.de
  baseurl_source: declared
  description: The Suche und Antwort API from Naturkompass24, for suche und antwort.
  name: Naturkompass24 Suche und Antwort API
  slug: naturkompass24-de-suche-und-antwort-api
- baseURL: https://api.naturkompass24.de
  baseurl_source: declared
  description: The Verfahren API from Naturkompass24, for verfahren.
  name: Naturkompass24 Verfahren API
  slug: naturkompass24-de-verfahren-api
- baseURL: https://api.naturkompass24.de
  baseurl_source: declared
  description: The Verzeichnis API from Naturkompass24, for verzeichnis.
  name: Naturkompass24 Verzeichnis API
  slug: naturkompass24-de-verzeichnis-api
- baseURL: https://api.naturkompass24.de
  baseurl_source: declared
  description: The Abzug API from Naturkompass24, for abzug.
  name: Naturkompass24 Abzug API
  slug: naturkompass24-de-abzug-api
artifact_total: 34
common:
- group: other
  href: https://artifacts.apis.io/naturkompass24-de/capabilities/naturkompass24-de-capability-edges.yml
  title: Naturkompass24 Business Capability Map
  type: CapabilityMap
  url: capabilities/naturkompass24-de-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/naturkompass24-de/mcp/naturkompass24-de-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/naturkompass24-de-mcp.yml
- group: agent
  href: https://artifacts.apis.io/naturkompass24-de/agentic-access/naturkompass24-de-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/naturkompass24-de-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/naturkompass24-de/rules/naturkompass24-de-rules.yml
  title: ''
  type: Spectral
  url: rules/naturkompass24-de-rules.yml
- group: design
  href: https://artifacts.apis.io/naturkompass24-de/json-ld/naturkompass24-de-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/naturkompass24-de-context.jsonld
- group: design
  href: https://artifacts.apis.io/naturkompass24-de/vocabulary/naturkompass24-de-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/naturkompass24-de-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/naturkompass24-de/data-model/naturkompass24-de-data-model.yml
  title: ''
  type: DataModel
  url: data-model/naturkompass24-de-data-model.yml
- group: auth
  href: https://artifacts.apis.io/naturkompass24-de/security/naturkompass24-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/naturkompass24-de-domain-security.yml
- group: design
  href: https://artifacts.apis.io/naturkompass24-de/errors/naturkompass24-de-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/naturkompass24-de-problem-types.yml
- group: design
  href: https://artifacts.apis.io/naturkompass24-de/conformance/naturkompass24-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/naturkompass24-de-conformance.yml
- group: agent
  href: https://artifacts.apis.io/naturkompass24-de/llms/naturkompass24-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/naturkompass24-de-llms.txt
- group: agent
  href: https://artifacts.apis.io/naturkompass24-de/well-known/naturkompass24-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/naturkompass24-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/naturkompass24-de/hosts/naturkompass24-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/naturkompass24-de-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://naturkompass24.de
- group: docs
  title: ''
  type: Documentation
  url: https://naturkompass24.de/de/schnittstelle
- group: docs
  title: ''
  type: APIReference
  url: https://api.naturkompass24.de/v1/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://naturkompass24.de/de/
- group: operate
  title: ''
  type: Support
  url: https://naturkompass24.de/de/kontakt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://naturkompass24.de/de/datenschutz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://naturkompass24.de/de/agb
- group: commercial
  title: ''
  type: Pricing
  url: https://naturkompass24.de/de/tarife
created: '2026-11-30'
description: Naturkompass24 is an open German register of naturopathic therapies that records which statutory health insurers (GKV) reimburse which therapies. It provides detailed entries including insurer, source, survey date and evidence summaries from official guidelines, the G‑BA, the BfArM and medical societies. The read‑only REST API (OpenAPI at https://api.naturkompass24.de/v1/openapi.json) requires no account or API key, supports up to 120 requests per minute, and distributes the data under a CC BY‑4.0 licence. Additionally, the register is accessible to AI agents via a public remote MCP server at https://api.naturkompass24.de/mcp (MCP Registry de.naturkompass24/register).
image: https://naturkompass24.de/og/start.png
json_schemas:
- name: AenderungDetail
  property_count: 16
  slug: naturkompass24-de-aenderung-detail
- name: AenderungenListe
  property_count: 15
  slug: naturkompass24-de-aenderungen-liste
- name: Antwort
  property_count: 24
  slug: naturkompass24-de-antwort
- name: BonusListe
  property_count: 15
  slug: naturkompass24-de-bonus-liste
- name: ErstattungListe
  property_count: 15
  slug: naturkompass24-de-erstattung-liste
- name: EvidenzListe
  property_count: 15
  slug: naturkompass24-de-evidenz-liste
- name: KasseDetail
  property_count: 13
  slug: naturkompass24-de-kasse-detail
- name: KassenListe
  property_count: 15
  slug: naturkompass24-de-kassen-liste
- name: Kennzahlen
  property_count: 10
  slug: naturkompass24-de-kennzahlen
- name: PflanzeDetail
  property_count: 22
  slug: naturkompass24-de-pflanze-detail
- name: PflanzenListe
  property_count: 15
  slug: naturkompass24-de-pflanzen-liste
- name: QuelleDetail
  property_count: 13
  slug: naturkompass24-de-quelle-detail
- name: QuellenListe
  property_count: 15
  slug: naturkompass24-de-quellen-liste
- name: Suchergebnis
  property_count: 9
  slug: naturkompass24-de-suchergebnis
- name: VerfahrenDetail
  property_count: 16
  slug: naturkompass24-de-verfahren-detail
- name: VerfahrenListe
  property_count: 15
  slug: naturkompass24-de-verfahren-liste
- name: Verzeichnis
  property_count: 14
  slug: naturkompass24-de-verzeichnis
jsonld:
- class_count: 31
  name: Naturkompass24 De Context
  property_count: 154
  slug: naturkompass24-de-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.naturkompass24.de; 10 tools listed.
  name: Naturkompass24 MCP server
  slug: naturkompass24-mcp-server
modified: '2026-12-05'
name: Naturkompass24
nav: Providers
network: true
overview: 'Naturkompass24 publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Änderungen API, Arzneipflanzen API, Bonus API, and 9 more. Tagged areas include Company, Health, Insurance, Germany, and Natural Medicine.


  The Naturkompass24 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Naturkompass24''s developer surface includes documentation, API reference, getting-started guide, support, pricing, and 16 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Naturkompass24 API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 2
  slug: naturkompass24-de-rules
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 16.6
      score: 12.8
      weight: 0.15
    base: 39.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.27
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 72.3
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Naturkompass24 Domain Security
  slug: naturkompass24-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: naturkompass24-de
tags:
- Company
- Health
- Insurance
- Germany
- Natural Medicine
website: https://naturkompass24.de
---
