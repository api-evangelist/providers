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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Kamer van Koophandel (KVK) Agentic Access
  operation_count: 10
  slug: kvk-nl-agentic-access
  summary_line: 10 operations
api_count: 10
apis:
- baseURL: https://api.kvk.nl/api
  baseurl_source: declared
  description: The Abonnement API from Kamer van Koophandel (KVK) — 2 operation(s) for abonnement.
  name: Kamer van Koophandel (KVK) Abonnement API
  slug: kvk-nl-abonnement-api
- baseURL: https://api.kvk.nl/api/v1
  baseurl_source: declared
  description: The Basisprofiel API from Kamer van Koophandel (KVK) — 4 operation(s) for basisprofiel.
  name: Kamer van Koophandel (KVK) Basisprofiel API
  slug: kvk-nl-basisprofiel-api
- baseURL: https://api.kvk.nl/api/v1
  baseurl_source: declared
  description: The naamgeving API from Kamer van Koophandel (KVK) — 1 operation(s) for naamgeving.
  name: Kamer van Koophandel (KVK) Naamgeving API
  slug: kvk-nl-naamgeving-api
- baseURL: https://api.kvk.nl/api
  baseurl_source: declared
  description: The Signaal API from Kamer van Koophandel (KVK) — 1 operation(s) for signaal.
  name: Kamer van Koophandel (KVK) Signaal API
  slug: kvk-nl-signaal-api
- baseURL: https://api.kvk.nl/api/v1
  baseurl_source: declared
  description: The Vestigingsprofiel API from Kamer van Koophandel (KVK) — 1 operation(s) for vestigingsprofiel.
  name: Kamer van Koophandel (KVK) Vestigingsprofiel API
  slug: kvk-nl-vestigingsprofiel-api
- baseURL: https://api.kvk.nl/api/v2
  baseurl_source: declared
  description: The Zoeken API from Kamer van Koophandel (KVK) — 1 operation(s) for zoeken.
  name: Kamer van Koophandel (KVK) Zoeken API
  slug: kvk-nl-zoeken-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/kvk-nl/capabilities/kvk-nl-capability-edges.yml
  title: Kamer van Koophandel (KVK) Business Capability Map
  type: CapabilityMap
  url: capabilities/kvk-nl-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/kvk-nl/well-known/kvk-nl-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kvk-nl-www-security.txt
- group: agent
  href: https://artifacts.apis.io/kvk-nl/well-known/kvk-nl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kvk-nl-well-known.yml
- group: agent
  href: https://artifacts.apis.io/kvk-nl/agentic-access/kvk-nl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kvk-nl-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/kvk-nl/plans/kvk-nl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kvk-nl-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kvk-nl/rules/kvk-nl-rules.yml
  title: ''
  type: Spectral
  url: rules/kvk-nl-rules.yml
- group: design
  href: https://artifacts.apis.io/kvk-nl/json-ld/kvk-nl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kvk-nl-context.jsonld
- group: design
  href: https://artifacts.apis.io/kvk-nl/vocabulary/kvk-nl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kvk-nl-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kvk-nl/data-model/kvk-nl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kvk-nl-data-model.yml
- group: operate
  href: https://artifacts.apis.io/kvk-nl/changelog/kvk-nl-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kvk-nl-changelog.yml
- group: design
  href: https://artifacts.apis.io/kvk-nl/conventions/kvk-nl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kvk-nl-conventions.yml
- group: start
  href: https://artifacts.apis.io/kvk-nl/sandbox/kvk-nl-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kvk-nl-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://www.ncsc.nl/dienstverlening/kwetsbaarheid-melden-cvd
- group: design
  href: https://artifacts.apis.io/kvk-nl/errors/kvk-nl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kvk-nl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kvk-nl/conformance/kvk-nl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kvk-nl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kvk-nl/llms/kvk-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kvk-nl-llms.txt
- group: other
  href: https://artifacts.apis.io/kvk-nl/hosts/kvk-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kvk-nl-hosts.yml
- group: auth
  href: https://artifacts.apis.io/kvk-nl/authentication/kvk-nl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kvk-nl-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.kvk.nl
- group: auth
  href: https://artifacts.apis.io/kvk-nl/security/kvk-nl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kvk-nl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kvk-nl/security/kvk-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kvk-nl-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.kvk.nl
- group: docs
  title: ''
  type: Documentation
  url: https://developers.kvk.nl/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://developers.kvk.nl/documentation/zoeken-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.kvk.nl/documentation/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.kvk.nl/documentation/release-notes
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.kvk.nl/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.kvk.nl/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kvk.nl/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kvk.nl
- group: operate
  title: ''
  type: Support
  url: https://developers.kvk.nl/faq
- group: start
  title: ''
  type: SignUp
  url: https://developers.kvk.nl/apply-for-apis
- group: start
  title: ''
  type: Login
  url: https://developers.kvk.nl/login
created: '2026-11-10'
description: Kamer van Koophandel (KVK), the Netherlands Chamber of Commerce, maintains the Dutch Business Register (Handelsregister). Through the KVK Developer Portal it offers paid REST APIs to search the register (Zoeken), retrieve basic company profiles (Basisprofiel), establishment profiles (Vestigingsprofiel) and trade names (Naamgeving), a change-signal subscription (Mutatieservice), plus open datasets, with a free test environment using fictitious data.
json_schemas:
- name: AbonnementenHalResponseType
  property_count: 2
  slug: kvk-nl-abonnementen-hal-response-type
- name: AbonnementenResponseType
  property_count: 2
  slug: kvk-nl-abonnementen-response-type
- name: Basisprofiel
  property_count: 11
  slug: kvk-nl-basisprofiel
- name: Eigenaar
  property_count: 7
  slug: kvk-nl-eigenaar
- name: Naamgeving
  property_count: 9
  slug: kvk-nl-naamgeving
- name: PagedSignalenHalType
  property_count: 7
  slug: kvk-nl-paged-signalen-hal-type
- name: PagedSignalenType
  property_count: 5
  slug: kvk-nl-paged-signalen-type
- name: Resultaat
  property_count: 7
  slug: kvk-nl-resultaat
- name: SignaalResponseType
  property_count: 1
  slug: kvk-nl-signaal-response-type
- name: VestigingList
  property_count: 6
  slug: kvk-nl-vestiging-list
- name: Vestiging
  property_count: 18
  slug: kvk-nl-vestiging
jsonld:
- class_count: 63
  name: Kvk Nl Context
  property_count: 156
  slug: kvk-nl-context
layout: provider
modified: '2026-11-10'
name: Kamer van Koophandel (KVK)
nav: Providers
network: true
overview: 'Kamer van Koophandel (KVK) publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Abonnement API, Basisprofiel API, Naamgeving API, and 3 more. Tagged areas include Company, Business Register, Government, Netherlands, and Company Data.


  The Kamer van Koophandel (KVK) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kamer van Koophandel (KVK)''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 26 more developer resources.'
plans:
- name: Kamer van Koophandel (KVK) Plans Pricing
  plan_count: 2
  slug: kvk-nl-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Kamer van Koophandel (KVK) Rate Limits
  slug: kvk-nl-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Kamer van Koophandel (KVK) API Rules
  rule_count: 52
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 4
  slug: kvk-nl-rules
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.97
      facet: regulatory
      mean: 13.3
      score: 33.1
      weight: 0.15
    base: 55.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.02
  coverage:
    artifact_dirs: 27
    catalog_earned: 71.8
    catalog_earned_first_party: 8.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 64.6
    developer_ergonomics: 60.5
    discoverability: 85.7
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/kvk-nl/kvk-nl-2026-12-08T223642.png
security:
- kind: authentication
  name: Kamer van Koophandel (KVK) Authentication
  slug: kvk-nl-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Kamer van Koophandel (KVK) Domain Security
  slug: kvk-nl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Kamer van Koophandel (KVK) Vulnerability Disclosure
  slug: kvk-nl-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kvk-nl
tags:
- Company
- Business Register
- Government
- Netherlands
- Company Data
- KYC
- Open Data
website: https://www.kvk.nl
---
