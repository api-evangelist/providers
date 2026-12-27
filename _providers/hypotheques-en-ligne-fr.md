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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for French property records automation
  name: Hypothèques en ligne API
  slug: hypoth-ques-en-ligne-api
- baseURL: https://api.hypotheques-en-ligne.fr
  baseurl_source: declared
  description: API REST pour automatiser les commandes de documents fonciers — états hypothécaires,
  name: Hypothèques en ligne — API Documents Fonciers API
  slug: hypoth-ques-en-ligne-api-documents-fonciers-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/hypotheques-en-ligne-fr/rules/hypotheques-en-ligne-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/hypotheques-en-ligne-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/hypotheques-en-ligne-fr/json-ld/hypotheques-en-ligne-fr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hypotheques-en-ligne-fr-context.jsonld
- group: design
  href: https://artifacts.apis.io/hypotheques-en-ligne-fr/vocabulary/hypotheques-en-ligne-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hypotheques-en-ligne-fr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hypotheques-en-ligne-fr/conformance/hypotheques-en-ligne-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hypotheques-en-ligne-fr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hypotheques-en-ligne-fr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hypotheques-en-ligne-fr/data-model/hypotheques-en-ligne-fr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hypotheques-en-ligne-fr-data-model.yml
- group: agent
  href: https://artifacts.apis.io/hypotheques-en-ligne-fr/llms/hypotheques-en-ligne-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hypotheques-en-ligne-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/hypotheques-en-ligne-fr/well-known/hypotheques-en-ligne-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hypotheques-en-ligne-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/hypotheques-en-ligne-fr/hosts/hypotheques-en-ligne-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hypotheques-en-ligne-fr-hosts.yml
- group: auth
  href: https://artifacts.apis.io/hypotheques-en-ligne-fr/security/hypotheques-en-ligne-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hypotheques-en-ligne-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hypotheques-en-ligne.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://www.hypotheques-en-ligne.fr/api-clients-partenaires/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.hypotheques-en-ligne.fr/api-clients-partenaires/#getting-started
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hypotheques-en-ligne.fr/politique-de-confidentialite
created: '2026-11-11'
description: Hypothèques en ligne provides online access to French property records, including mortgage status, deed copies, co‑ownership regulations, and property valuation documents. Clients such as real‑estate agents, notaries, banks, and private individuals can order official extracts, verify ownership, and obtain legal documents quickly via the web platform. The service emphasizes speed, security, and compliance with French property law, offering AI‑assisted analysis and a range of professional packs.
image: https://www.hypotheques-en-ligne.fr/wp-content/uploads/2020/12/carte-interactive-2-1024x633.png
json_schemas:
- name: ActeRequest
  property_count: 7
  slug: hypotheques-en-ligne-fr-acte-request
- name: CommandeStatusResponse
  property_count: 5
  slug: hypotheques-en-ligne-fr-commande-status-response
- name: CommuneSearchResponse
  property_count: 4
  slug: hypotheques-en-ligne-fr-commune-search-response
- name: DocCoproRequest
  property_count: 8
  slug: hypotheques-en-ligne-fr-doc-copro-request
- name: EhfMultiRequest
  property_count: 13
  slug: hypotheques-en-ligne-fr-ehf-multi-request
- name: EhfMultiResponse
  property_count: 4
  slug: hypotheques-en-ligne-fr-ehf-multi-response
jsonld:
- class_count: 14
  name: Hypotheques En Ligne Fr Context
  property_count: 42
  slug: hypotheques-en-ligne-fr-context
layout: provider
modified: '2026-11-11'
name: Hypothèques en ligne
nav: Providers
network: true
overview: 'Hypothèques en ligne publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including — API Documents Fonciers API, and 1 more. Tagged areas include Company.


  The Hypothèques en ligne catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hypothèques en ligne''s developer surface includes documentation, getting-started guide, and 12 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Hypothèques en ligne API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: hypotheques-en-ligne-fr-rules
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.55
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 55.2
    developer_ergonomics: 22.7
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.6
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hypotheques-en-ligne-fr/hypotheques-en-ligne-fr-2026-12-08T215658.png
security:
- kind: domain-security
  name: Hypothèques en ligne Domain Security
  slug: hypotheques-en-ligne-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-commande
  slug: hypotheques-en-ligne-fr-get-commande
  url: https://artifacts.apis.io/hypotheques-en-ligne-fr/skills/hypotheques-en-ligne-fr-get-commande.md
slug: hypotheques-en-ligne-fr
tags:
- Company
website: https://hypotheques-en-ligne.fr/
---
