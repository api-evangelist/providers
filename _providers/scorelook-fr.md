---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dry_run_mode: true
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: ScoreLook Agentic Access
  operation_count: 180
  slug: scorelook-fr-agentic-access
  summary_line: 180 operations · 10 acting
api_count: 1
apis:
- baseURL: https://scorelook.fr
  baseurl_source: declared
  description: Demandes de test boutique, sans paiement ni photo privée.
  name: ScoreLook B2B API
  slug: scorelook-fr-b2b-api
- baseURL: https://scorelook.fr
  baseurl_source: declared
  description: Kits opérateur pour pins Capucine et outreach boutiques, read-only.
  name: ScoreLook Distribution API
  slug: scorelook-fr-distribution-api
- baseURL: https://scorelook.fr
  baseurl_source: declared
  description: Statut légal, champs manquants, packs opérateur sans secrets.
  name: ScoreLook Legal API
  slug: scorelook-fr-legal-api
- baseURL: https://scorelook.fr
  baseurl_source: declared
  description: 'Manifestes et endpoint MCP : lecture publique et demandes de rappel consenties.'
  name: ScoreLook MCP API
  slug: scorelook-fr-mcp-api
- baseURL: https://scorelook.fr
  baseurl_source: declared
  description: The Proofs API from ScoreLook — 1 operation(s) for proofs.
  name: ScoreLook Proofs API
  slug: scorelook-fr-proofs-api
- baseURL: https://scorelook.fr
  baseurl_source: declared
  description: Pistes shopping publiques et critères d’achat.
  name: ScoreLook Shopping API
  slug: scorelook-fr-shopping-api
- baseURL: https://scorelook.fr
  baseurl_source: declared
  description: Recherche, fetch, recommandations et Capucine.
  name: ScoreLook Style API
  slug: scorelook-fr-style-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/scorelook-fr/agentic-access/scorelook-fr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scorelook-fr-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/scorelook-fr/plans/scorelook-fr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scorelook-fr-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scorelook-fr/rules/scorelook-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/scorelook-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/scorelook-fr/json-ld/scorelook-fr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scorelook-fr-context.jsonld
- group: design
  href: https://artifacts.apis.io/scorelook-fr/vocabulary/scorelook-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scorelook-fr-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scorelook-fr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scorelook-fr/data-model/scorelook-fr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scorelook-fr-data-model.yml
- group: design
  href: https://artifacts.apis.io/scorelook-fr/errors/scorelook-fr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scorelook-fr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scorelook-fr/conformance/scorelook-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scorelook-fr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scorelook-fr/llms/scorelook-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scorelook-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/scorelook-fr/well-known/scorelook-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scorelook-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/scorelook-fr/hosts/scorelook-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scorelook-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/scorelook-fr/vendors/scorelook-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scorelook-fr-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://scorelook.fr/legal/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scorelook.fr/legal/cgu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scorelook.fr/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://scorelook.fr/login
- group: docs
  title: ''
  type: APIReference
  url: https://scorelook.fr/llms.txt
- group: auth
  href: https://artifacts.apis.io/scorelook-fr/security/scorelook-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scorelook-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scorelook.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://scorelook.fr/blog
- group: company
  title: ''
  type: Blog
  url: https://scorelook.fr/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://scorelook.fr/methode
created: '2026-11-24'
description: ScoreLook is a French fashion technology platform that uses AI to create complete outfits, offering genuine leather shoes, clothing, and makeup recommendations. The service provides style guides, comparative analyses, and personalized look creation without requiring user accounts, aiming to help consumers choose coordinated ensembles based on real materials and AI‑generated styling advice.
image: https://scorelook.fr/static/images/landing-capucine-satin-leather.webp
json_schemas:
- name: ScoreLookResponse
  property_count: 6
  slug: scorelook-fr-score-look-response
jsonld:
- class_count: 3
  name: Scorelook Fr Context
  property_count: 19
  slug: scorelook-fr-context
layout: provider
modified: '2026-11-24'
name: ScoreLook
nav: Providers
network: true
overview: 'ScoreLook publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including B2B API, Distribution API, Legal API, and 4 more. Tagged areas include Company, Fashion, Artificial Intelligence, Styling, and French.


  The ScoreLook catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ScoreLook''s developer surface includes API reference, documentation, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: ScoreLook Plans Pricing
  plan_count: 4
  slug: scorelook-fr-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: ScoreLook API Rules
  rule_count: 52
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 4
  slug: scorelook-fr-rules
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.17
  coverage:
    artifact_dirs: 22
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 64.9
    developer_ergonomics: 20.3
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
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
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: ScoreLook Domain Security
  slug: scorelook-fr-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: scorelook-fr-check-readiness
  slug: scorelook-fr-check-readiness
  url: https://artifacts.apis.io/scorelook-fr/skills/scorelook-fr-check-readiness.md
- name: scorelook-fr-search-shopping-leads
  slug: scorelook-fr-search-shopping-leads
  url: https://artifacts.apis.io/scorelook-fr/skills/scorelook-fr-search-shopping-leads.md
slug: scorelook-fr
tags:
- Company
- Fashion
- Artificial Intelligence
- Styling
- French
website: https://scorelook.fr/
---
