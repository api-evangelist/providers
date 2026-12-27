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
    dry_run_mode: na
    dynamic_client_registration: false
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
  score: 25.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: MedCE Hub Agentic Access
  operation_count: 10
  slug: medcehub-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- baseURL: https://api.medcehub.com/v1
  baseurl_source: declared
  description: CME conferences, medical conferences and CE meetings in the US.
  name: MedCE Hub Conferences API
  slug: medcehub-conferences-api
- baseURL: https://api.medcehub.com/v1
  baseurl_source: declared
  description: Professions, specialties, states, mandatory topics and credit types.
  name: MedCE Hub Reference API
  slug: medcehub-reference-api
- baseURL: https://api.medcehub.com/v1
  baseurl_source: declared
  description: CME and CE requirements for license renewal by state and profession.
  name: MedCE Hub Requirements API
  slug: medcehub-requirements-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/medcehub/agentic-access/medcehub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/medcehub-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/medcehub/rules/medcehub-rules.yml
  title: ''
  type: Spectral
  url: rules/medcehub-rules.yml
- group: design
  href: https://artifacts.apis.io/medcehub/json-ld/medcehub-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/medcehub-context.jsonld
- group: design
  href: https://artifacts.apis.io/medcehub/vocabulary/medcehub-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/medcehub-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/medcehub/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/medcehub/data-model/medcehub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/medcehub-data-model.yml
- group: design
  href: https://artifacts.apis.io/medcehub/errors/medcehub-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/medcehub-problem-types.yml
- group: design
  href: https://artifacts.apis.io/medcehub/conformance/medcehub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/medcehub-conformance.yml
- group: agent
  href: https://artifacts.apis.io/medcehub/llms/medcehub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medcehub-llms.txt
- group: other
  href: https://artifacts.apis.io/medcehub/hosts/medcehub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/medcehub-hosts.yml
- group: other
  href: https://artifacts.apis.io/medcehub/vendors/medcehub-vendors.yml
  title: ''
  type: Vendors
  url: vendors/medcehub-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medcehub.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medcehub.com/privacy
- group: auth
  href: https://artifacts.apis.io/medcehub/security/medcehub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medcehub-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://medcehub.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.medcehub.com/
created: '2026-11-24'
description: MedCE Hub provides a searchable directory of CME (Continuing Medical Education) and CE (Continuing Education) conferences across the United States for physicians, nurse practitioners, nurses, veterinarians, pharmacists, and other health professionals. The site aggregates official conference information, licensing requirements, and CE credit details, linking to source organizers and offering tools such as a multi‑state CE planner and conference finder. All data is regularly verified by the editorial team.
image: https://medcehub.com/assets/img/og-default.jpg
json_schemas:
- name: ConferenceCollection
  property_count: 3
  slug: medcehub-conference-collection
- name: ConferenceDocument
  property_count: 2
  slug: medcehub-conference-document
- name: IndexDocument
  property_count: 3
  slug: medcehub-index-document
- name: ReferenceCollection
  property_count: 3
  slug: medcehub-reference-collection
- name: RequirementDocument
  property_count: 2
  slug: medcehub-requirement-document
- name: RequirementIndex
  property_count: 3
  slug: medcehub-requirement-index
jsonld:
- class_count: 14
  name: Medcehub Context
  property_count: 65
  slug: medcehub-context
layout: provider
modified: '2026-11-24'
name: MedCE Hub
nav: Providers
network: true
overview: 'MedCE Hub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Conferences API, Reference API, and Requirements API. Tagged areas include Company, Healthcare, Education, Conferences, and Directory.


  The MedCE Hub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MedCE Hub''s developer surface includes documentation and 15 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: MedCE Hub API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: medcehub-rules
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 12.1
      score: 10.6
      weight: 0.15
    base: 36.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.64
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
    contract_quality: 67.3
    developer_ergonomics: 15.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/medcehub/medcehub-2026-12-08T230539.png
security:
- kind: domain-security
  name: MedCE Hub Domain Security
  slug: medcehub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: medcehub
tags:
- Company
- Healthcare
- Education
- Conferences
- Directory
website: https://medcehub.com/
---
