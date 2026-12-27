---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: MedBill Analyzer Agentic Access
  operation_count: 10
  slug: medbillanalyzer-com-agentic-access
  summary_line: 10 operations · 6 acting
api_count: 1
apis:
- baseURL: https://app.medbillanalyzer.com
  baseurl_source: declared
  description: The Capabilities API from MedBill Analyzer — 1 operation(s) for capabilities.
  name: MedBill Analyzer Capabilities API
  slug: medbillanalyzer-com-capabilities-api
- baseURL: https://app.medbillanalyzer.com
  baseurl_source: declared
  description: The Cases API from MedBill Analyzer — 6 operation(s) for cases.
  name: MedBill Analyzer Cases API
  slug: medbillanalyzer-com-cases-api
- baseURL: https://app.medbillanalyzer.com
  baseurl_source: declared
  description: The Uploads API from MedBill Analyzer — 2 operation(s) for uploads.
  name: MedBill Analyzer Uploads API
  slug: medbillanalyzer-com-uploads-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/medbillanalyzer-com/agentic-access/medbillanalyzer-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/medbillanalyzer-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/medbillanalyzer-com/plans/medbillanalyzer-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/medbillanalyzer-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/medbillanalyzer-com/rules/medbillanalyzer-com-rules.yml
  title: ''
  type: Spectral
  url: rules/medbillanalyzer-com-rules.yml
- group: design
  href: https://artifacts.apis.io/medbillanalyzer-com/json-ld/medbillanalyzer-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/medbillanalyzer-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/medbillanalyzer-com/vocabulary/medbillanalyzer-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/medbillanalyzer-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/medbillanalyzer-com/data-model/medbillanalyzer-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/medbillanalyzer-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/medbillanalyzer-com/errors/medbillanalyzer-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/medbillanalyzer-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/medbillanalyzer-com/conformance/medbillanalyzer-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/medbillanalyzer-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/medbillanalyzer-com/hosts/medbillanalyzer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/medbillanalyzer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/medbillanalyzer-com/vendors/medbillanalyzer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/medbillanalyzer-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medbillanalyzer.com/terms
- group: operate
  title: ''
  type: Support
  url: https://medbillanalyzer.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medbillanalyzer.com/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://medbillanalyzer.com/docs
- group: auth
  href: https://artifacts.apis.io/medbillanalyzer-com/security/medbillanalyzer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medbillanalyzer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://medbillanalyzer.com/
created: '2026-11-18'
description: MedBill Analyzer is a California‑based service that lets consumers compare medical provider bills with the Explanation of Benefits (EOB) from their insurer. By uploading both documents, the platform highlights discrepancies in charges, allowances, and patient responsibility, helping users identify billing errors and ask providers targeted questions. The free scan provides a summary, while detailed letters and scripts are available for a modest fee. Built by RMK Capital, Inc., the service aims to increase transparency in medical billing and reduce surprise medical bills.
image: https://medbillanalyzer.com/og-image.png
json_schemas:
- name: FindingPreview
  property_count: 3
  slug: medbillanalyzer-com-finding-preview
- name: Finding
  property_count: 9
  slug: medbillanalyzer-com-finding
jsonld:
- class_count: 4
  name: Medbillanalyzer Com Context
  property_count: 29
  slug: medbillanalyzer-com-context
layout: provider
modified: '2026-11-18'
name: MedBill Analyzer
nav: Providers
network: true
overview: 'MedBill Analyzer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Capabilities API, Cases API, and Uploads API. Tagged areas include Medical Billing, Healthcare, Fintech, Transparency, and Consumer.


  The MedBill Analyzer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MedBill Analyzer''s developer surface includes support, API reference, and 14 more developer resources.'
plans:
- name: MedBill Analyzer Plans Pricing
  plan_count: 2
  slug: medbillanalyzer-com-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: MedBill Analyzer API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 3
  slug: medbillanalyzer-com-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.82
  coverage:
    artifact_dirs: 20
    catalog_earned: 67.8
    catalog_earned_first_party: 8.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 65.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.8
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/medbillanalyzer-com/medbillanalyzer-com-2026-12-08T230532.png
security:
- kind: domain-security
  name: MedBill Analyzer Domain Security
  slug: medbillanalyzer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: medbillanalyzer-com
tags:
- Medical Billing
- Healthcare
- Fintech
- Transparency
- Consumer
website: https://medbillanalyzer.com/
---
