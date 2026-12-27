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
    agent_skills: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: ReLaEx – Engineers Agentic Access
  operation_count: 12
  slug: relaex-engineers-de-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.relaex-engineers.de
  baseurl_source: declared
  description: Compares two revisions of a discrete MOSFET datasheet (PDF) and reports changed VDS, ID, VGS, RDS(on), VTH, QG, RthJC and TJ max values with page, table row and quote for both revisions, unchanged val
  name: ReLaEx – Engineers Datasheet API
  slug: relaex-engineers-de-datasheet-api
- baseURL: https://api.relaex-engineers.de
  baseurl_source: declared
  description: 'Extracts tables from text-based PDFs with page, bounding box and a quality level per table; detects header rows, titles and footnotes, merges tables continued across pages only with evidence; returns '
  name: ReLaEx – Engineers Documents API
  slug: relaex-engineers-de-documents-api
- baseURL: https://api.relaex-engineers.de
  baseurl_source: declared
  description: 'Validates product feeds against Google Merchant Center, Shopify product CSV and Meta Commerce Catalog: required fields, allowed values with a hint for localized synonyms, GTIN check digit, price forma'
  name: ReLaEx – Engineers Merchant API
  slug: relaex-engineers-de-merchant-api
- baseURL: https://api.relaex-engineers.de
  baseurl_source: declared
  description: Health, JSON schemas and discovery documents.
  name: ReLaEx – Engineers Meta API
  slug: relaex-engineers-de-meta-api
- baseURL: https://api.relaex-engineers.de
  baseurl_source: declared
  description: 'Turns a supplier list, ERP or shop export into an import-ready product file for Shopify, Google Merchant Center or WooCommerce, or into the columns of your own JSON Schema: recognises the source colum'
  name: ReLaEx – Engineers Schema API
  slug: relaex-engineers-de-schema-api
- baseURL: https://api.relaex-engineers.de
  baseurl_source: declared
  description: 'Compares two supplier price lists (old vs. new) per SKU: the real unit price change after normalising price, currency, pack size and price basis, new and removed items, availability changes, across-th'
  name: ReLaEx – Engineers Supplier API
  slug: relaex-engineers-de-supplier-api
- baseURL: https://api.relaex-engineers.de
  baseurl_source: declared
  description: 'Compares two versions of any table (price list, BOM, product export, report): finds the key column, matches rows, and lists added, removed and changed rows with the old and new value of every changed '
  name: ReLaEx – Engineers Tables API
  slug: relaex-engineers-de-tables-api
- baseURL: https://api.relaex-engineers.de
  baseurl_source: declared
  description: Usage counters per API key and admin statistics.
  name: ReLaEx – Engineers Usage API
  slug: relaex-engineers-de-usage-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/relaex-engineers-de/capabilities/relaex-engineers-de-capability-edges.yml
  title: ReLaEx – Engineers Business Capability Map
  type: CapabilityMap
  url: capabilities/relaex-engineers-de-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/relaex-engineers-de/agentic-access/relaex-engineers-de-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/relaex-engineers-de-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/relaex-engineers-de/rules/relaex-engineers-de-rules.yml
  title: ''
  type: Spectral
  url: rules/relaex-engineers-de-rules.yml
- group: design
  href: https://artifacts.apis.io/relaex-engineers-de/json-ld/relaex-engineers-de-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/relaex-engineers-de-context.jsonld
- group: design
  href: https://artifacts.apis.io/relaex-engineers-de/vocabulary/relaex-engineers-de-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/relaex-engineers-de-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/relaex-engineers-de/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/relaex-engineers-de/data-model/relaex-engineers-de-data-model.yml
  title: ''
  type: DataModel
  url: data-model/relaex-engineers-de-data-model.yml
- group: design
  href: https://artifacts.apis.io/relaex-engineers-de/errors/relaex-engineers-de-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/relaex-engineers-de-problem-types.yml
- group: design
  href: https://artifacts.apis.io/relaex-engineers-de/conformance/relaex-engineers-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/relaex-engineers-de-conformance.yml
- group: agent
  href: https://artifacts.apis.io/relaex-engineers-de/llms/relaex-engineers-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/relaex-engineers-de-llms.txt
- group: agent
  href: https://artifacts.apis.io/relaex-engineers-de/well-known/relaex-engineers-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/relaex-engineers-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/relaex-engineers-de/hosts/relaex-engineers-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/relaex-engineers-de-hosts.yml
- group: other
  href: https://artifacts.apis.io/relaex-engineers-de/vendors/relaex-engineers-de-vendors.yml
  title: ''
  type: Vendors
  url: vendors/relaex-engineers-de-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.relaex-engineers.de/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.relaex-engineers.de/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://api.relaex-engineers.de/docs
- group: auth
  href: https://artifacts.apis.io/relaex-engineers-de/security/relaex-engineers-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relaex-engineers-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://relaex-engineers.de/
- group: docs
  title: ''
  type: Documentation
  url: https://www.relaex-engineers.de/leistungen
- group: other
  title: ''
  type: Projects
  url: https://www.relaex-engineers.de/projekte
- group: company
  title: ''
  type: About
  url: https://www.relaex-engineers.de/ueber-uns
- group: operate
  title: ''
  type: Contact
  url: https://www.relaex-engineers.de/kontakt
- group: docs
  title: ''
  type: Documentation
  url: https://www.relaex-engineers.de/en/
created: '2026-11-22'
description: ReLaEx – Engineers is a founder‑led engineering consultancy based in Passau, Germany, specializing in PCB layout, schematic development, redesign and retrofit of electronic hardware. They serve EU customers with remote collaboration, offering detailed design reviews and custom PCB solutions for industrial automation and sensor applications.
image: https://www.relaex-engineers.de/img/og-de.jpg
json_schemas:
- name: Body_datasheet_compare_v1_datasheet_compare_post
  property_count: 5
  slug: relaex-engineers-de-body-datasheet-compare-v1-datasheet-compare-post
- name: Body_merchant_validate_v1_merchant_validate_post
  property_count: 4
  slug: relaex-engineers-de-body-merchant-validate-v1-merchant-validate-post
- name: Body_schema_normalize_v1_schema_normalize_post
  property_count: 4
  slug: relaex-engineers-de-body-schema-normalize-v1-schema-normalize-post
- name: Body_supplier_compare_v1_supplier_compare_post
  property_count: 7
  slug: relaex-engineers-de-body-supplier-compare-v1-supplier-compare-post
- name: Body_table_diff_v1_tables_diff_post
  property_count: 5
  slug: relaex-engineers-de-body-table-diff-v1-tables-diff-post
- name: ChangesRequest
  property_count: 2
  slug: relaex-engineers-de-changes-request
jsonld:
- class_count: 9
  name: Relaex Engineers De Context
  property_count: 19
  slug: relaex-engineers-de-context
layout: provider
modified: '2026-11-22'
name: ReLaEx – Engineers
nav: Providers
network: true
overview: 'ReLaEx – Engineers publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Datasheet API, Documents API, Merchant API, and 5 more. Tagged areas include Engineering, PCB, Design, Retrofit, and EU.


  The ReLaEx – Engineers catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ReLaEx – Engineers'' developer surface includes API reference, documentation, and 21 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: ReLaEx – Engineers API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 2
  slug: relaex-engineers-de-rules
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 15.1
      score: 12.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.62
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
    contract_governance: 35.6
    contract_quality: 64.5
    developer_ergonomics: 18.0
    discoverability: 83.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: ReLaEx – Engineers Domain Security
  slug: relaex-engineers-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: relaex-engineers-de-compare-datasheet
  slug: relaex-engineers-de-compare-datasheet
  url: https://artifacts.apis.io/relaex-engineers-de/skills/relaex-engineers-de-compare-datasheet.md
slug: relaex-engineers-de
tags:
- Engineering
- PCB
- Design
- Retrofit
- EU
- Company
website: https://relaex-engineers.de/
---
