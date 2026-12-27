---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Encuadrado Agentic Access
  operation_count: 2
  slug: encuadrado-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://encuadrado.com/api/public/v1
  baseurl_source: declared
  description: Consultar ventanas de atención disponibles
  name: Encuadrado Horarios disponibles API
  slug: encuadrado-horarios-disponibles-api
- baseURL: https://encuadrado.com/api/public/v1
  baseurl_source: declared
  description: Crear citas para un servicio
  name: Encuadrado Reservas API
  slug: encuadrado-reservas-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/encuadrado/agentic-access/encuadrado-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/encuadrado-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/encuadrado/rate-limits/encuadrado-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/encuadrado-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/encuadrado/plans/encuadrado-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/encuadrado-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/encuadrado/rules/encuadrado-rules.yml
  title: ''
  type: Spectral
  url: rules/encuadrado-rules.yml
- group: design
  href: https://artifacts.apis.io/encuadrado/json-ld/encuadrado-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/encuadrado-context.jsonld
- group: design
  href: https://artifacts.apis.io/encuadrado/vocabulary/encuadrado-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/encuadrado-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/encuadrado/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/encuadrado/data-model/encuadrado-data-model.yml
  title: ''
  type: DataModel
  url: data-model/encuadrado-data-model.yml
- group: design
  href: https://artifacts.apis.io/encuadrado/conventions/encuadrado-conventions.yml
  title: ''
  type: Conventions
  url: conventions/encuadrado-conventions.yml
- group: design
  href: https://artifacts.apis.io/encuadrado/lifecycle/encuadrado-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/encuadrado-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/encuadrado/errors/encuadrado-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/encuadrado-error-codes.yml
- group: design
  href: https://artifacts.apis.io/encuadrado/errors/encuadrado-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/encuadrado-problem-types.yml
- group: design
  href: https://artifacts.apis.io/encuadrado/conformance/encuadrado-conformance.yml
  title: ''
  type: Conformance
  url: conformance/encuadrado-conformance.yml
- group: other
  href: https://artifacts.apis.io/encuadrado/overlays/encuadrado-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/encuadrado-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/encuadrado/llms/encuadrado-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/encuadrado-llms.txt
- group: auth
  href: https://artifacts.apis.io/encuadrado/well-known/encuadrado-ayuda-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/encuadrado-ayuda-security.txt
- group: agent
  href: https://artifacts.apis.io/encuadrado/well-known/encuadrado-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/encuadrado-well-known.yml
- group: other
  href: https://artifacts.apis.io/encuadrado/hosts/encuadrado-hosts.yml
  title: ''
  type: Hosts
  url: hosts/encuadrado-hosts.yml
- group: build
  href: https://artifacts.apis.io/encuadrado/integrations/encuadrado-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/encuadrado-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/encuadrado/vendors/encuadrado-vendors.yml
  title: ''
  type: Vendors
  url: vendors/encuadrado-vendors.yml
- group: auth
  href: https://artifacts.apis.io/encuadrado/authentication/encuadrado-authentication.yml
  title: ''
  type: Authentication
  url: authentication/encuadrado-authentication.yml
- group: auth
  href: https://artifacts.apis.io/encuadrado/security/encuadrado-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/encuadrado-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.encuadrado.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.encuadrado.com/precio
- group: company
  title: ''
  type: Blog
  url: https://www.encuadrado.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://ayuda.encuadrado.com/es/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.encuadrado.com/
- group: start
  title: ''
  type: SignUp
  url: https://encuadrado.com/onboarding/pre-google
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ayuda.encuadrado.com/es/articles/5749439-terminos-y-condiciones-profesionales-usuarios
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ayuda.encuadrado.com/es/articles/14690897-privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/encuadrado
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.encuadrado.com/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/encuadrado
- group: company
  title: ''
  type: Twitter
  url: https://x.com/soyencuadrado
created: '2026-12-15'
description: Encuadrado is a practice-management platform for independent professionals, mainly in healthcare (psychologists, nutritionists, physiotherapists, midwives, doctors and others), serving Chile and Mexico. It combines online scheduling, payment collection, electronic receipts/invoices (boletas), WhatsApp and email reminders, clinical records, prescriptions, session packages and a storefront for selling content, plus a public directory where patients find and book professionals. The company is backed by Y Combinator.
image: https://cdn.prod.website-files.com/6232253a9b3753dba6905be2/6b1abe703f7761affe4cbc03_d460195b26323aa314ebfec90584703c_miniatura%20web-coni.jpg
json_schemas:
- name: BookingResponse
  property_count: 6
  slug: encuadrado-booking-response
- name: CreateBookingRequest
  property_count: 1
  slug: encuadrado-create-booking-request
- name: TimeSlot
  property_count: 2
  slug: encuadrado-time-slot
jsonld:
- class_count: 7
  name: Encuadrado Context
  property_count: 41
  slug: encuadrado-context
layout: provider
modified: '2026-12-15'
name: Encuadrado
nav: Providers
network: true
overview: 'Encuadrado publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Horarios disponibles API and Reservas API. Tagged areas include Company, Healthcare, Practice Management, Scheduling, and Payments.


  The Encuadrado catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Encuadrado''s developer surface includes authentication, pricing, engineering blog, signup flow, and 30 more developer resources.'
plans:
- name: Encuadrado Plans Pricing
  plan_count: 3
  slug: encuadrado-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Encuadrado Rate Limits
  slug: encuadrado-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Encuadrado API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: encuadrado-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 12.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.37
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.4
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.1
    developer_ergonomics: 41.3
    discoverability: 83.9
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - chile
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
  previous_composite: 53.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Encuadrado Authentication
  slug: encuadrado-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Encuadrado Domain Security
  slug: encuadrado-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: encuadrado-book-an-appointment
  slug: encuadrado-book-an-appointment
  url: https://artifacts.apis.io/encuadrado/skills/encuadrado-book-an-appointment.md
slug: encuadrado
tags:
- Company
- Healthcare
- Practice Management
- Scheduling
- Payments
- Invoicing
- Electronic Health Records
- Chile
- Mexico
website: https://www.encuadrado.com/
---
