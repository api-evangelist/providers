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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Rebase Agentic Access
  operation_count: 26
  slug: rebasedev-com-br-agentic-access
  summary_line: 26 operations · 11 acting
api_count: 1
apis:
- baseURL: https://rebasedev.com.br
  baseurl_source: declared
  description: O catálogo, só leitura.
  name: Rebase Catálogo API
  slug: rebasedev-com-br-cat-logo-api
- baseURL: https://rebasedev.com.br
  baseurl_source: declared
  description: 'A lista da conta dona do token: vagas acompanhadas, externas, ocultas e skills. Lê e escreve, só nela.'
  name: Rebase Seus dados API
  slug: rebasedev-com-br-seus-dados-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/rebasedev-com-br/capabilities/rebasedev-com-br-capability-edges.yml
  title: Rebase Business Capability Map
  type: CapabilityMap
  url: capabilities/rebasedev-com-br-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rebasedev-com-br/agentic-access/rebasedev-com-br-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rebasedev-com-br-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/rebasedev-com-br/rules/rebasedev-com-br-rules.yml
  title: ''
  type: Spectral
  url: rules/rebasedev-com-br-rules.yml
- group: design
  href: https://artifacts.apis.io/rebasedev-com-br/json-ld/rebasedev-com-br-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rebasedev-com-br-context.jsonld
- group: design
  href: https://artifacts.apis.io/rebasedev-com-br/vocabulary/rebasedev-com-br-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rebasedev-com-br-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rebasedev-com-br/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rebasedev-com-br/data-model/rebasedev-com-br-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rebasedev-com-br-data-model.yml
- group: design
  href: https://artifacts.apis.io/rebasedev-com-br/errors/rebasedev-com-br-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rebasedev-com-br-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rebasedev-com-br/conformance/rebasedev-com-br-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rebasedev-com-br-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rebasedev-com-br/llms/rebasedev-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rebasedev-com-br-llms.txt
- group: agent
  href: https://artifacts.apis.io/rebasedev-com-br/well-known/rebasedev-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rebasedev-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/rebasedev-com-br/hosts/rebasedev-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rebasedev-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/rebasedev-com-br/vendors/rebasedev-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rebasedev-com-br-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rebasedev-com-br/authentication/rebasedev-com-br-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rebasedev-com-br-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rebasedev-com-br/security/rebasedev-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rebasedev-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rebasedev.com.br/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rebasedev.com.br/jobs/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rebasedev.com.br/jobs/privacidade
- group: docs
  title: ''
  type: APIReference
  url: https://rebasedev.com.br/jobs/api
- group: docs
  title: ''
  type: Documentation
  url: https://rebasedev.com.br/blog
- group: company
  title: ''
  type: Newsletter
  url: https://rebasedev.com.br/newsletter
created: '2026-11-22'
description: Rebase offers mentorship programs for Brazilian developers aiming for remote international positions, providing group and individual sessions, career guidance, and networking opportunities. The platform, founded by former CTO and CEO Frederico Maia and developer advocate Gabs Ferreira, leverizes 18 years of market experience to help devs improve resumes, interview skills, and secure higher-paying remote jobs.
image: https://rebasedev.com.br/og-image.png
json_schemas:
- name: AcompanharRequest
  property_count: 13
  slug: rebasedev-com-br-acompanhar-request
- name: CvDaVagaResponse
  property_count: 1
  slug: rebasedev-com-br-cv-da-vaga-response
- name: IndiceResponse
  property_count: 1
  slug: rebasedev-com-br-indice-response
- name: MetaResponse
  property_count: 1
  slug: rebasedev-com-br-meta-response
- name: SkillsResponse
  property_count: 1
  slug: rebasedev-com-br-skills-response
- name: VagaExternaRequest
  property_count: 17
  slug: rebasedev-com-br-vaga-externa-request
jsonld:
- class_count: 28
  name: Rebasedev Com Br Context
  property_count: 82
  slug: rebasedev-com-br-context
layout: provider
modified: '2026-11-22'
name: Rebase
nav: Providers
network: true
overview: 'Rebase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Catálogo API and Seus dados API. Tagged areas include Company, Mentorship, Remote Jobs, Career Development, and Brazil.


  The Rebase catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rebase''s developer surface includes authentication, API reference, documentation, and 18 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Rebase API Rules
  rule_count: 61
  severity_counts:
    error: 51
    hint: 0
    info: 4
    warn: 6
  slug: rebasedev-com-br-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.4
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 71.5
    developer_ergonomics: 34.2
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Rebase Authentication
  slug: rebasedev-com-br-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Rebase Domain Security
  slug: rebasedev-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: rebasedev-com-br
tags:
- Company
- Mentorship
- Remote Jobs
- Career Development
- Brazil
website: https://rebasedev.com.br/
---
