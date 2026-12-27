---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Tlaloc Agentic Access
  operation_count: 28
  slug: tlaloc-sh-agentic-access
  summary_line: 28 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.tlaloc.sh/mx
  baseurl_source: declared
  description: Banxico SPEI payment proofs (CEP).
  name: Tlaloc CEP API
  slug: tlaloc-sh-cep-api
- baseURL: https://api.tlaloc.sh/mx
  baseurl_source: declared
  description: SAT CFDI status, query, issue and cancel.
  name: Tlaloc CFDI API
  slug: tlaloc-sh-cfdi-api
- baseURL: https://api.tlaloc.sh/mx
  baseurl_source: declared
  description: CURP validation against RENAPO (single + batch).
  name: Tlaloc CURP API
  slug: tlaloc-sh-curp-api
- baseURL: https://api.tlaloc.sh/mx
  baseurl_source: declared
  description: Search over the **Diario Oficial de la Federación** — the full corpus, updated daily. Search publications by meaning or keywords, browse the entities they mention (organizations, companies, programs…)
  name: Tlaloc DOF API
  slug: tlaloc-sh-dof-api
- baseURL: https://api.tlaloc.sh/mx
  baseurl_source: declared
  description: The Geo API from Tlaloc — 4 operation(s) for geo.
  name: Tlaloc Geo API
  slug: tlaloc-sh-geo-api
- baseURL: https://api.tlaloc.sh/mx
  baseurl_source: declared
  description: The Healthz API from Tlaloc — 1 operation(s) for healthz.
  name: Tlaloc Healthz API
  slug: tlaloc-sh-healthz-api
- baseURL: https://api.tlaloc.sh/mx
  baseurl_source: declared
  description: The Mexico API API from Tlaloc — 1 operation(s) for mexico api.
  name: Tlaloc Mexico API
  slug: tlaloc-sh-mexico-api-api
- baseURL: https://api.tlaloc.sh/mx
  baseurl_source: declared
  description: IFT PNN phone-number metadata.
  name: Tlaloc Phone Numbers API
  slug: tlaloc-sh-phone-numbers-api
- baseURL: https://api.tlaloc.sh/mx
  baseurl_source: declared
  description: The Readyz API from Tlaloc — 1 operation(s) for readyz.
  name: Tlaloc Readyz API
  slug: tlaloc-sh-readyz-api
- baseURL: https://api.tlaloc.sh/mx
  baseurl_source: declared
  description: RFC validation against SAT.
  name: Tlaloc RFC API
  slug: tlaloc-sh-rfc-api
- baseURL: https://api.tlaloc.sh/mx
  baseurl_source: declared
  description: SEPOMEX postal-code lookups.
  name: Tlaloc ZIP Codes API
  slug: tlaloc-sh-zip-codes-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/tlaloc-sh/capabilities/tlaloc-sh-capability-edges.yml
  title: Tlaloc Business Capability Map
  type: CapabilityMap
  url: capabilities/tlaloc-sh-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tlaloc-sh/agentic-access/tlaloc-sh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tlaloc-sh-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tlaloc-sh/rules/tlaloc-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/tlaloc-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/tlaloc-sh/json-ld/tlaloc-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tlaloc-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/tlaloc-sh/vocabulary/tlaloc-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tlaloc-sh-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tlaloc-sh/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tlaloc-sh/data-model/tlaloc-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tlaloc-sh-data-model.yml
- group: design
  href: https://artifacts.apis.io/tlaloc-sh/conventions/tlaloc-sh-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tlaloc-sh-conventions.yml
- group: design
  href: https://artifacts.apis.io/tlaloc-sh/conventions/tlaloc-sh-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tlaloc-sh-conventions.yml
- group: design
  href: https://artifacts.apis.io/tlaloc-sh/errors/tlaloc-sh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tlaloc-sh-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tlaloc-sh/conformance/tlaloc-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tlaloc-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tlaloc-sh/llms/tlaloc-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tlaloc-sh-llms.txt
- group: agent
  href: https://artifacts.apis.io/tlaloc-sh/well-known/tlaloc-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tlaloc-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/tlaloc-sh/hosts/tlaloc-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tlaloc-sh-hosts.yml
- group: docs
  title: ''
  type: APIReference
  url: https://api.tlaloc.sh/mx/docs
- group: auth
  href: https://artifacts.apis.io/tlaloc-sh/authentication/tlaloc-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tlaloc-sh-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tlaloc-sh/security/tlaloc-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tlaloc-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tlaloc.sh/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tlaloc.sh/en/pricing.html
- group: company
  title: ''
  type: Blog
  url: https://www.tlaloc.sh/en/blog/
- group: operate
  title: ''
  type: Contact
  url: https://www.tlaloc.sh/en/contact.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tlaloc.sh/en/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tlaloc.sh/en/legal/privacy.html
created: '2026-11-26'
description: Tlaloc provides Mexican data validation APIs, offering services such as CURP, RFC, postal code, phone number, and SPEI payment proof validation. The APIs pull from official sources like RENAPO, SEPOMEX, and Banco de México, delivering reliable, secure, and pay‑per‑call access without subscription requirements. Tlaloc aims to simplify integration of Mexico’s official data into applications, supporting both English and Spanish locales.
image: https://www.tlaloc.sh/img/og-image.jpg
json_schemas:
- name: CEPDownloadResponse
  property_count: 12
  slug: tlaloc-sh-cepdownload-response
- name: CFDIQueryRequest
  property_count: 12
  slug: tlaloc-sh-cfdiquery-request
- name: CurpBatchSummary
  property_count: 20
  slug: tlaloc-sh-curp-batch-summary
- name: CURPDataResponse
  property_count: 13
  slug: tlaloc-sh-curpdata-response
- name: PhoneNumberResponse
  property_count: 19
  slug: tlaloc-sh-phone-number-response
- name: ZipCodeResponse
  property_count: 13
  slug: tlaloc-sh-zip-code-response
jsonld:
- class_count: 20
  name: Tlaloc Sh Context
  property_count: 137
  slug: tlaloc-sh-context
layout: provider
modified: '2026-11-26'
name: Tlaloc
nav: Providers
network: true
overview: 'Tlaloc publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including CEP API, CFDI API, CURP API, and 8 more. Tagged areas include Company, Data Validation, Mexico, Payments, and Services.


  The Tlaloc catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tlaloc''s developer surface includes API reference, authentication, pricing, engineering blog, and 19 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Tlaloc API Rules
  rule_count: 50
  severity_counts:
    error: 38
    hint: 0
    info: 4
    warn: 8
  slug: tlaloc-sh-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.11
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 66.3
    developer_ergonomics: 22.7
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tlaloc Authentication
  slug: tlaloc-sh-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tlaloc Domain Security
  slug: tlaloc-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: tlaloc-sh-cfdi-query-workflow
  slug: tlaloc-sh-cfdi-query-workflow
  url: https://artifacts.apis.io/tlaloc-sh/skills/tlaloc-sh-cfdi-query-workflow.md
- name: tlaloc-sh-curp-batch-lookup
  slug: tlaloc-sh-curp-batch-lookup
  url: https://artifacts.apis.io/tlaloc-sh/skills/tlaloc-sh-curp-batch-lookup.md
slug: tlaloc-sh
tags:
- Company
- Data Validation
- Mexico
- Payments
- Services
website: https://tlaloc.sh/
---
