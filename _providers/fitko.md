---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    protected_resource_metadata: documented
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: FITKO Agentic Access
  operation_count: 30
  slug: fitko-agentic-access
  summary_line: 30 operations · 10 acting
api_count: 2
apis:
- baseURL: https://routing-api-prod.fit-connect.fitko.net/v1/
  baseurl_source: declared
  description: 'Routing API of FIT-Connect: find the responsible administrative area and destination for a service (by Leistungsschlüssel/LeiKa key and regional key) so senders can address submissions.'
  name: FIT-Connect Routing API
  slug: fit-connect-routing-api
- baseURL: https://submission-api-testing.fit-connect.fitko.dev
  baseurl_source: declared
  description: Diese Gruppe umfasst alle Endpunkte für das Empfangen von Antworten auf Einreichungen.
  name: FITKO Antwort empfangen API
  slug: fitko-antwort-empfangen-api
- baseURL: https://submission-api-testing.fit-connect.fitko.dev
  baseurl_source: declared
  description: Diese Gruppe umfasst alle Endpunkte für das Versenden von Antworten auf Einreichungen.
  name: FITKO Antwort senden API
  slug: fitko-antwort-senden-api
- baseURL: https://routing-api-testing.fit-connect.fitko.dev/v1/
  baseurl_source: declared
  description: Methoden zum ermitteln von Gebieten.
  name: FITKO Area API
  slug: fitko-area-api
- baseURL: https://submission-api-testing.fit-connect.fitko.dev
  baseurl_source: declared
  description: Diese Gruppe enthält alle Endpunkte, die für das Versenden von Einreichungen an einen Zustellpunkt notwendig sind.
  name: FITKO Einreichungsübermittlung API
  slug: fitko-einreichungs-bermittlung-api
- baseURL: https://submission-api-testing.fit-connect.fitko.dev
  baseurl_source: declared
  description: Diese Gruppe umfasst alle Endpunkte, die für den Empfang und die Abfrage von Einreichungen notwendig sind.
  name: FITKO Einreichungsempfang API
  slug: fitko-einreichungsempfang-api
- baseURL: https://submission-api-testing.fit-connect.fitko.dev
  baseurl_source: declared
  description: Unter dieser Gruppe sind alle Endpunkte organisiert, die fachliche Informationen über die Instanz des Zustelldienstes liefern.
  name: FITKO Fachlich API
  slug: fitko-fachlich-api
- baseURL: https://submission-api-testing.fit-connect.fitko.dev
  baseurl_source: declared
  description: The Search API from FITKO — 1 operation(s) for search.
  name: FITKO Search API
  slug: fitko-search-api
- baseURL: https://routing-api-testing.fit-connect.fitko.dev/v1/
  baseurl_source: declared
  description: Unter dieser Gruppe sind alle Endpunkte organisiert, die technische Informationen über die Instanz des Routingdienstes liefern.
  name: FITKO Technisch API
  slug: fitko-technisch-api
- baseURL: https://submission-api-testing.fit-connect.fitko.dev
  baseurl_source: declared
  description: Unter dieser Gruppe sind alle Endpunkte organisiert, die sich auf einen Vorgang (Case) in beziehen.
  name: FITKO Vorgangsverwaltung API
  slug: fitko-vorgangsverwaltung-api
- baseURL: https://submission-api-testing.fit-connect.fitko.dev
  baseurl_source: declared
  description: Webhooks (Callbacks), über die FIT-Connect sendende und empfangende Systeme über Ereignisse benachrichtigt.
  name: FITKO Webhooks API
  slug: fitko-webhooks-api
artifact_total: 32
asyncapis:
- description: ''
  name: Fitko Webhooks
  slug: fitko-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/fitko/agentic-access/fitko-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fitko-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fitko/rules/fitko-rules.yml
  title: ''
  type: Spectral
  url: rules/fitko-rules.yml
- group: design
  href: https://artifacts.apis.io/fitko/json-ld/fitko-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fitko-context.jsonld
- group: design
  href: https://artifacts.apis.io/fitko/vocabulary/fitko-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fitko-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fitko/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fitko/asyncapi/fitko-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fitko-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fitko/data-model/fitko-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fitko-data-model.yml
- group: design
  href: https://artifacts.apis.io/fitko/conventions/fitko-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fitko-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.fitko.de/meta/responsible-disclosure/
- group: design
  href: https://artifacts.apis.io/fitko/lifecycle/fitko-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fitko-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fitko/errors/fitko-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fitko-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fitko/conformance/fitko-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fitko-conformance.yml
- group: auth
  href: https://artifacts.apis.io/fitko/well-known/fitko-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fitko-security.txt
- group: auth
  href: https://artifacts.apis.io/fitko/well-known/fitko-fitko-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fitko-fitko-security.txt
- group: auth
  href: https://artifacts.apis.io/fitko/well-known/fitko-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fitko-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/fitko/well-known/fitko-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fitko-well-known.yml
- group: other
  href: https://artifacts.apis.io/fitko/hosts/fitko-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fitko-hosts.yml
- group: build
  href: https://artifacts.apis.io/fitko/packages/fitko-packages.yml
  title: ''
  type: Packages
  url: packages/fitko-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FITKO
- group: auth
  href: https://artifacts.apis.io/fitko/scopes/fitko-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fitko-scopes.yml
- group: auth
  href: https://artifacts.apis.io/fitko/authentication/fitko-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fitko-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fitko/security/fitko-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fitko-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fitko/security/fitko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fitko-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fitko.de/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.fitko.de/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fitko.de/fit-connect/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fitko.de/fit-connect/docs/getting-started/get-started/
- group: build
  title: ''
  type: SDKs
  url: https://docs.fitko.de/fit-connect/docs/sdks/overview/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.fitko.de/fit-connect/docs/changelog/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.fitko.de/fit-connect/docs/development/discontinuation/
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.fitko.de/fit-connect/docs/roadmap/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.fitko.de/fit-connect/docs/details/terms-of-use-prod/
- group: operate
  title: ''
  type: Support
  url: https://docs.fitko.de/fit-connect/docs/contact/kontakt/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fitko.de/datenschutz
- group: company
  title: ''
  type: Blog
  url: https://www.fitko.de/aktuelles
- group: build
  title: ''
  type: SourceCode
  url: https://git.fitko.de/fit-connect
created: '2026-11-24'
description: FITKO (Föderale IT-Kooperation) is the public-law institution of the German federal and state governments that coordinates federal IT cooperation and administrative digitalisation. It operates FIT-Connect, the federal transport infrastructure that carries encrypted submissions (applications and reports) from online services to the responsible administration, publishing OpenAPI contracts for the Submission API and Routing API, plus Java, .NET and JavaScript SDKs, and runs the Federal Development Portal (docs.fitko.de) for FIT standards.
json_schemas:
- name: Ergebnis einer Gebietessuche.
  property_count: 4
  slug: fitko-area-result
- name: attachment-limits
  property_count: 1
  slug: fitko-attachment-limits
- name: Objekt zum Erzeugen einer Einreichung
  property_count: 7
  slug: fitko-create-submission
- name: Zustellpunkt
  property_count: 8
  slug: fitko-destination-public
- name: Technisches Serviceinformationen
  property_count: 1
  slug: fitko-info
- name: JSON Web Key (JWK)
  property_count: 7
  slug: fitko-jwk
- name: Routingergebnisse
  property_count: 4
  slug: fitko-route-result
- name: Einreichung
  property_count: 11
  slug: fitko-submission
- name: Einreichung
  property_count: 11
  slug: fitko-submission-with-process
jsonld:
- class_count: 55
  name: Fitko Context
  property_count: 97
  slug: fitko-context
layout: provider
modified: '2026-11-24'
name: FITKO
nav: Providers
network: true
overview: 'FITKO publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including FIT-Connect Routing API, Antwort empfangen API, Antwort senden API, and 8 more. Tagged areas include Company, Government, Public Sector, E-Government, and Germany.


  The FITKO catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FITKO''s developer surface includes authentication, documentation, getting-started guide, changelog, support, engineering blog, and 30 more developer resources.'
plans:
- name: FITKO Plans Pricing
  plan_count: 0
  slug: fitko-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: FITKO Rate Limits
  slug: fitko-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: FITKO API Rules
  rule_count: 61
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 12
  slug: fitko-rules
scopes:
- name: FITKO Scopes
  scope_count: 4
  slug: fitko-scopes
  summary_line: 4 scopes · clientCredentials
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.87
      facet: regulatory
      mean: 13.3
      score: 39.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.71
  coverage:
    artifact_dirs: 26
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 73.9
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FITKO Authentication
  slug: fitko-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: FITKO Domain Security
  slug: fitko-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: FITKO Vulnerability Disclosure
  slug: fitko-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: fitko-receive-submissions
  slug: fitko-receive-submissions
  url: https://artifacts.apis.io/fitko/skills/fitko-receive-submissions.md
- name: fitko-send-submission
  slug: fitko-send-submission
  url: https://artifacts.apis.io/fitko/skills/fitko-send-submission.md
slug: fitko
tags:
- Company
- Government
- Public Sector
- E-Government
- Germany
- Digital Administration
- Interoperability
website: https://fitko.de/
---
