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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Wikitólica Agentic Access
  operation_count: 2
  slug: wikitolica-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://www.wikitolica.com
  baseurl_source: declared
  description: Operaciones relacionadas con artículos de la enciclopedia
  name: Wikitólica Articulos API
  slug: wikitolica-com-articulos-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/wikitolica-com/agentic-access/wikitolica-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wikitolica-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/wikitolica-com/rules/wikitolica-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wikitolica-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wikitolica-com/json-ld/wikitolica-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wikitolica-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wikitolica-com/vocabulary/wikitolica-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wikitolica-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wikitolica-com/data-model/wikitolica-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wikitolica-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.wikitolica.com/a/aviso-legal/
- group: design
  href: https://artifacts.apis.io/wikitolica-com/errors/wikitolica-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wikitolica-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wikitolica-com/conformance/wikitolica-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wikitolica-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wikitolica-com/llms/wikitolica-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wikitolica-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/wikitolica-com/well-known/wikitolica-com-wikitolica-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wikitolica-com-wikitolica-security.txt
- group: auth
  href: https://artifacts.apis.io/wikitolica-com/well-known/wikitolica-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wikitolica-com-security.txt
- group: agent
  href: https://artifacts.apis.io/wikitolica-com/well-known/wikitolica-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wikitolica-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wikitolica-com/hosts/wikitolica-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wikitolica-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wikitolica-com/vendors/wikitolica-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wikitolica-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wikitolica-com/security/wikitolica-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wikitolica-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wikitolica-com/security/wikitolica-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wikitolica-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wikitolica.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.wikitolica.com/q/quienes-somos/
created: '2026-11-28'
description: Wikitólica is an online Catholic encyclopedia in Spanish, founded in Spain in 2025. It aims to make the doctrinal and historical heritage of the Catholic Church accessible to Spanish‑speaking audiences worldwide, with academic rigor and fidelity to the Magisterium. The site offers thousands of articles, covering doctrine, history, saints, liturgy, moral teaching and tradition, and is freely accessible.
json_schemas:
- name: SugList
  property_count: 0
  slug: wikitolica-com-sug-list
jsonld:
- class_count: 1
  name: Wikitolica Com Context
  property_count: 1
  slug: wikitolica-com-context
layout: provider
modified: '2026-11-28'
name: Wikitólica
nav: Providers
network: true
overview: 'Wikitólica publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Articulos API. Tagged areas include Catholic, Encyclopedia, Spanish, Religion, and Education.


  The Wikitólica catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wikitólica''s developer surface includes documentation and 17 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Wikitólica API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: wikitolica-com-rules
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 18.4
      score: 24.6
      weight: 0.15
    base: 29.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.63
  coverage:
    artifact_dirs: 17
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 48.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 63.7
    developer_ergonomics: 9.3
    discoverability: 80.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Wikitólica Domain Security
  slug: wikitolica-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Wikitólica Vulnerability Disclosure
  slug: wikitolica-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wikitolica-com
tags:
- Catholic
- Encyclopedia
- Spanish
- Religion
- Education
website: https://www.wikitolica.com/
---
