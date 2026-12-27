---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 0
  name: Nivult Agentic Access
  operation_count: 109
  slug: nivult-agentic-access
  summary_line: 109 operations · 41 acting
api_count: 2
apis:
- baseURL: https://api.nivult.com
  baseurl_source: declared
  description: Credit usage and field-level coverage.
  name: Nivult Account & Coverage API
  slug: nivult-account-coverage-api
- baseURL: https://api.nivult.com
  baseurl_source: declared
  description: The Auth API from Nivult, for auth.
  name: Nivult Auth API
  slug: nivult-auth-api
- baseURL: https://api.nivult.com
  baseurl_source: declared
  description: The Booking API from Nivult, for booking.
  name: Nivult Booking API
  slug: nivult-booking-api
- baseURL: https://api.nivult.com
  baseurl_source: declared
  description: The clienti API from Nivult, for clienti.
  name: Nivult Clienti API
  slug: nivult-clienti-api
- baseURL: https://api.nivult.com
  baseurl_source: declared
  description: The Cluster API from Nivult, for cluster.
  name: Nivult Cluster API
  slug: nivult-cluster-api
- baseURL: https://api.nivult.com
  baseurl_source: declared
  description: Company records and employer details.
  name: Nivult Companies API
  slug: nivult-companies-api
- baseURL: https://api.nivult.com
  baseurl_source: declared
  description: The Copertura API from Nivult, for copertura.
  name: Nivult Copertura API
  slug: nivult-copertura-api
- baseURL: https://api.nivult.com
  baseurl_source: declared
  description: The Cruscotto API from Nivult, for cruscotto.
  name: Nivult Cruscotto API
  slug: nivult-cruscotto-api
- baseURL: https://api.nivult.com
  baseurl_source: declared
  description: At-least-once new, updated and closed events since a cursor or timestamp; consumers upsert idempotently by job id.
  name: Nivult Delta Feed API
  slug: nivult-delta-feed-api
- baseURL: https://api.nivult.com
  baseurl_source: declared
  description: The Favicon API from Nivult, for favicon.
  name: Nivult Favicon API
  slug: nivult-favicon-api
- baseURL: https://api.nivult.com
  baseurl_source: declared
  description: Search active job postings with filters and cursor pagination.
  name: Nivult Jobs API
  slug: nivult-jobs-api
- baseURL: https://api.nivult.com
  baseurl_source: declared
  description: The Logo API from Nivult, for logo.
  name: Nivult Logo API
  slug: nivult-logo-api
- baseURL: https://api.nivult.com
  baseurl_source: declared
  description: The Me API from Nivult, for me.
  name: Nivult Me API
  slug: nivult-me-api
- baseURL: https://api.nivult.com
  baseurl_source: declared
  description: The Nivult API from Nivult, for nivult.
  name: Nivult Nivult API
  slug: nivult-nivult-api
- baseURL: https://api.nivult.com
  baseurl_source: declared
  description: The Portale API from Nivult, for portale.
  name: Nivult Portale API
  slug: nivult-portale-api
- baseURL: https://api.nivult.com
  baseurl_source: declared
  description: Anonymous samples, previews and dataset statistics.
  name: Nivult Public Demo API
  slug: nivult-public-demo-api
- baseURL: https://api.nivult.com
  baseurl_source: declared
  description: The Ricerca API from Nivult, for ricerca.
  name: Nivult Ricerca API
  slug: nivult-ricerca-api
- baseURL: https://api.nivult.com
  baseurl_source: declared
  description: The Vetrina API from Nivult, for vetrina.
  name: Nivult Vetrina API
  slug: nivult-vetrina-api
- baseURL: https://api.nivult.com
  baseurl_source: declared
  description: The Vocabolari API from Nivult, for vocabolari.
  name: Nivult Vocabolari API
  slug: nivult-vocabolari-api
- baseURL: https://api.nivult.com
  baseurl_source: declared
  description: The Webhooks API from Nivult, for webhooks.
  name: Nivult Webhooks API
  slug: nivult-webhooks-api
artifact_total: 40
asyncapis:
- description: ''
  name: Nivult Webhooks
  slug: nivult-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/nivult/agentic-access/nivult-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nivult-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nivult/plans/nivult-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nivult-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nivult/rules/nivult-rules.yml
  title: ''
  type: Spectral
  url: rules/nivult-rules.yml
- group: design
  href: https://artifacts.apis.io/nivult/json-ld/nivult-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nivult-context.jsonld
- group: design
  href: https://artifacts.apis.io/nivult/vocabulary/nivult-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nivult-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nivult/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nivult/asyncapi/nivult-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nivult-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nivult/data-model/nivult-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nivult-data-model.yml
- group: design
  href: https://artifacts.apis.io/nivult/conventions/nivult-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nivult-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nivult/authentication/nivult-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nivult-authentication.yml
- group: design
  href: https://artifacts.apis.io/nivult/errors/nivult-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nivult-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nivult/conformance/nivult-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nivult-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nivult/llms/nivult-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nivult-llms.txt
- group: agent
  href: https://artifacts.apis.io/nivult/well-known/nivult-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nivult-well-known.yml
- group: other
  href: https://artifacts.apis.io/nivult/hosts/nivult-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nivult-hosts.yml
- group: other
  href: https://artifacts.apis.io/nivult/vendors/nivult-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nivult-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.nivult.com</code
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nivult
- group: auth
  href: https://artifacts.apis.io/nivult/security/nivult-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nivult-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nivult.com
- group: docs
  title: ''
  type: Documentation
  url: https://nivult.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://nivult.com/docs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nivult.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nivult.com/privacy
created: '2026-12-14'
description: Nivult provides a B2B SaaS platform delivering auditable hiring and company data. It aggregates information from over 77 ATS platforms and public portals, enriches official registries, and offers daily delivery via REST API, delta feeds, or JSONL. Customers can integrate workforce and company insights into their applications for analytics, compliance, and talent acquisition workflows.
json_schemas:
- name: Company
  property_count: 45
  slug: nivult-company
- name: DemoCompanyPage
  property_count: 4
  slug: nivult-demo-company-page
- name: DemoJobPage
  property_count: 4
  slug: nivult-demo-job-page
- name: DemoStats
  property_count: 12
  slug: nivult-demo-stats
- name: DemoTechnologies
  property_count: 4
  slug: nivult-demo-technologies
- name: FiltriCluster
  property_count: 21
  slug: nivult-filtri-cluster
- name: NuovaRicerca
  property_count: 3
  slug: nivult-nuova-ricerca
- name: PreferenzeUtente
  property_count: 9
  slug: nivult-preferenze-utente
- name: Prenotazione
  property_count: 7
  slug: nivult-prenotazione
- name: ProfiloCv
  property_count: 5
  slug: nivult-profilo-cv
- name: StatoOfferta
  property_count: 13
  slug: nivult-stato-offerta
- name: Usage
  property_count: 13
  slug: nivult-usage
jsonld:
- class_count: 38
  name: Nivult Context
  property_count: 213
  slug: nivult-context
layout: provider
modified: '2026-12-14'
name: Nivult
nav: Providers
network: true
overview: 'Nivult publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Account & Coverage API, Auth API, Booking API, and 17 more. Tagged areas include B2B, Software-as-a-Service, Hiring Data, and Company Data.


  The Nivult catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Nivult''s developer surface includes authentication, documentation, API reference, and 21 more developer resources.'
plans:
- name: Nivult Plans Pricing
  plan_count: 2
  slug: nivult-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Nivult API Rules
  rule_count: 50
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 4
  slug: nivult-rules
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.04
  coverage:
    artifact_dirs: 24
    catalog_earned: 63.8
    catalog_earned_first_party: 8.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 65.2
    developer_ergonomics: 39.0
    discoverability: 78.6
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 26.3
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Nivult Authentication
  slug: nivult-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Nivult Domain Security
  slug: nivult-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: nivult-get-user-offers
  slug: nivult-get-user-offers
  url: https://artifacts.apis.io/nivult/skills/nivult-get-user-offers.md
slug: nivult
tags:
- B2B
- Software-as-a-Service
- Hiring Data
- Company Data
website: https://nivult.com
---
