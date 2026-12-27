---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Insourcia Agentic Access
  operation_count: 31
  slug: insourcia-io-agentic-access
  summary_line: 31 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.insourcia.io/v1
  baseurl_source: declared
  description: Vérification d'authentification
  name: Insourcia Auth API
  slug: insourcia-io-auth-api
- baseURL: https://api.insourcia.io/v1
  baseurl_source: declared
  description: Fiche société
  name: Insourcia Company API
  slug: insourcia-io-company-api
- baseURL: https://api.insourcia.io/v1
  baseurl_source: declared
  description: Dirigeants
  name: Insourcia Directors API
  slug: insourcia-io-directors-api
- baseURL: https://api.insourcia.io/v1
  baseurl_source: declared
  description: Lecture des documents archivés du registre INPI (bilans, actes)
  name: Insourcia Documents API
  slug: insourcia-io-documents-api
- baseURL: https://api.insourcia.io/v1
  baseurl_source: declared
  description: Chronologie des événements d'une société (annonces BODACC, dépôts de comptes, marchés publics, changements de dirigeants)
  name: Insourcia Events API
  slug: insourcia-io-events-api
- baseURL: https://api.insourcia.io/v1
  baseurl_source: declared
  description: Données financières
  name: Insourcia Financials API
  slug: insourcia-io-financials-api
- baseURL: https://api.insourcia.io/v1
  baseurl_source: declared
  description: Recherche de sociétés
  name: Insourcia Search API
  slug: insourcia-io-search-api
- baseURL: https://api.insourcia.io/v1
  baseurl_source: declared
  description: Recherches sauvegardées et listes de surveillance de sociétés
  name: Insourcia Veille API
  slug: insourcia-io-veille-api
- baseURL: https://api.insourcia.io/v1
  baseurl_source: declared
  description: Webhooks sortants signés (HMAC-SHA256) pour les événements de veille
  name: Insourcia Webhooks API
  slug: insourcia-io-webhooks-api
artifact_total: 26
asyncapis:
- description: ''
  name: Insourcia Io Webhooks
  slug: insourcia-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/insourcia-io/capabilities/insourcia-io-capability-edges.yml
  title: Insourcia Business Capability Map
  type: CapabilityMap
  url: capabilities/insourcia-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/insourcia-io/agentic-access/insourcia-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/insourcia-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/insourcia-io/rate-limits/insourcia-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/insourcia-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/insourcia-io/plans/insourcia-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/insourcia-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/insourcia-io/rules/insourcia-io-rules.yml
  title: ''
  type: Spectral
  url: rules/insourcia-io-rules.yml
- group: design
  href: https://artifacts.apis.io/insourcia-io/json-ld/insourcia-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/insourcia-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/insourcia-io/vocabulary/insourcia-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/insourcia-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/insourcia-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/insourcia-io/asyncapi/insourcia-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/insourcia-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/insourcia-io/data-model/insourcia-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/insourcia-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/insourcia-io/cli/insourcia-io-cli.yml
  title: ''
  type: CLI
  url: cli/insourcia-io-cli.yml
- group: design
  href: https://artifacts.apis.io/insourcia-io/conventions/insourcia-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/insourcia-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/insourcia-io/conventions/insourcia-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/insourcia-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/insourcia-io/authentication/insourcia-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/insourcia-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/insourcia-io/errors/insourcia-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/insourcia-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/insourcia-io/conformance/insourcia-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/insourcia-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/insourcia-io/llms/insourcia-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/insourcia-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/insourcia-io/well-known/insourcia-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/insourcia-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/insourcia-io/hosts/insourcia-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/insourcia-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/insourcia-io/vendors/insourcia-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/insourcia-io-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://insourcia.io/news/
- group: start
  title: ''
  type: Login
  url: https://app.insourcia.io/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://insourcia.io/changelog/
- group: auth
  href: https://artifacts.apis.io/insourcia-io/security/insourcia-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insourcia-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://insourcia.io/
- group: docs
  title: ''
  type: Documentation
  url: https://insourcia.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://insourcia.io/docs/api-reference/
- group: commercial
  title: ''
  type: Pricing
  url: https://insourcia.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://insourcia.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://insourcia.io/terms/
created: '2026-11-12'
description: Insourcia provides private market intelligence for AI agents, offering a searchable database of over 29.8 million companies, their financials, directors, and legal announcements. Users can query company data, receive structured results, and integrate the service via a REST API for automated workflows. The platform includes tools for risk assessment, acquisition targeting, and market monitoring, with documentation, pricing, and demo options available on its website.
image: https://insourcia.io/og-cover-app.png
json_schemas:
- name: CompanyGraph
  property_count: 4
  slug: insourcia-io-company-graph
- name: Company
  property_count: 31
  slug: insourcia-io-company
- name: CompanySearchResult
  property_count: 13
  slug: insourcia-io-company-search-result
- name: CreditsBlock
  property_count: 8
  slug: insourcia-io-credits-block
- name: DirectorEmailReveal
  property_count: 16
  slug: insourcia-io-director-email-reveal
- name: Financials
  property_count: 12
  slug: insourcia-io-financials
jsonld:
- class_count: 24
  name: Insourcia Io Context
  property_count: 174
  slug: insourcia-io-context
layout: provider
modified: '2026-11-12'
name: Insourcia
nav: Providers
network: true
overview: 'Insourcia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Auth API, Company API, Directors API, and 6 more. Tagged areas include Private Market Intelligence, AI Integration, Financial Data, Company Search, and Risk Assessment.


  The Insourcia catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Insourcia''s developer surface includes CLI, authentication, changelog, documentation, API reference, pricing, and 24 more developer resources.'
plans:
- name: Insourcia Plans Pricing
  plan_count: 13
  slug: insourcia-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: Insourcia Rate Limits
  slug: insourcia-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Insourcia API Rules
  rule_count: 63
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 8
  slug: insourcia-io-rules
score:
  band: strong
  composite: 56.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.4
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 76.9
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/insourcia-io/insourcia-io-2026-12-08T220756.png
security:
- kind: authentication
  name: Insourcia Authentication
  slug: insourcia-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Insourcia Domain Security
  slug: insourcia-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: insourcia-io-reveal-director-email
  slug: insourcia-io-reveal-director-email
  url: https://artifacts.apis.io/insourcia-io/skills/insourcia-io-reveal-director-email.md
- name: insourcia-io-search-companies-enrich
  slug: insourcia-io-search-companies-enrich
  url: https://artifacts.apis.io/insourcia-io/skills/insourcia-io-search-companies-enrich.md
- name: insourcia-io-veille-read-and-mark
  slug: insourcia-io-veille-read-and-mark
  url: https://artifacts.apis.io/insourcia-io/skills/insourcia-io-veille-read-and-mark.md
slug: insourcia-io
tags:
- Private Market Intelligence
- AI Integration
- Financial Data
- Company Search
- Risk Assessment
website: https://insourcia.io/
---
