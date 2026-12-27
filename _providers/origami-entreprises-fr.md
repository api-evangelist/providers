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
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Origami Entreprises Agentic Access
  operation_count: 16
  slug: origami-entreprises-fr-agentic-access
  summary_line: 16 operations
api_count: 1
apis:
- baseURL: https://origami-entreprises.fr
  baseurl_source: declared
  description: 'Webhooks sortants : Origami POST vers votre endpoint à chaque alerte sur une entreprise suivie. Signés HMAC-SHA256, retentés, journalisés. Formule Pro.'
  name: Origami Entreprises Alertes (webhooks) API
  slug: origami-entreprises-fr-alertes-webhooks-api
- baseURL: https://origami-entreprises.fr
  baseurl_source: declared
  description: The Dirigeant API from Origami Entreprises — 1 operation(s) for dirigeant.
  name: Origami Entreprises Dirigeant API
  slug: origami-entreprises-fr-dirigeant-api
- baseURL: https://origami-entreprises.fr
  baseurl_source: declared
  description: The Entreprise API from Origami Entreprises — 5 operation(s) for entreprise.
  name: Origami Entreprises Entreprise API
  slug: origami-entreprises-fr-entreprise-api
- baseURL: https://origami-entreprises.fr
  baseurl_source: declared
  description: Fiches entreprises et autocomplétion
  name: Origami Entreprises Entreprises API
  slug: origami-entreprises-fr-entreprises-api
- baseURL: https://origami-entreprises.fr
  baseurl_source: declared
  description: The Suggestions API from Origami Entreprises — 1 operation(s) for suggestions.
  name: Origami Entreprises Suggestions API
  slug: origami-entreprises-fr-suggestions-api
artifact_total: 18
asyncapis:
- description: ''
  name: Origami Entreprises Fr Webhooks
  slug: origami-entreprises-fr-webhooks
common:
- group: other
  href: https://artifacts.apis.io/origami-entreprises-fr/capabilities/origami-entreprises-fr-capability-edges.yml
  title: Origami Entreprises Business Capability Map
  type: CapabilityMap
  url: capabilities/origami-entreprises-fr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/origami-entreprises-fr/agentic-access/origami-entreprises-fr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/origami-entreprises-fr-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/origami-entreprises-fr/rules/origami-entreprises-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/origami-entreprises-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/origami-entreprises-fr/json-ld/origami-entreprises-fr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/origami-entreprises-fr-context.jsonld
- group: design
  href: https://artifacts.apis.io/origami-entreprises-fr/vocabulary/origami-entreprises-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/origami-entreprises-fr-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/origami-entreprises-fr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/origami-entreprises-fr/asyncapi/origami-entreprises-fr-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/origami-entreprises-fr-webhooks.yml
- group: design
  href: https://artifacts.apis.io/origami-entreprises-fr/data-model/origami-entreprises-fr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/origami-entreprises-fr-data-model.yml
- group: design
  href: https://artifacts.apis.io/origami-entreprises-fr/errors/origami-entreprises-fr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/origami-entreprises-fr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/origami-entreprises-fr/conformance/origami-entreprises-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/origami-entreprises-fr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/origami-entreprises-fr/llms/origami-entreprises-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/origami-entreprises-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/origami-entreprises-fr/well-known/origami-entreprises-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/origami-entreprises-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/origami-entreprises-fr/hosts/origami-entreprises-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/origami-entreprises-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/origami-entreprises-fr/vendors/origami-entreprises-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/origami-entreprises-fr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://origami-entreprises.fr/mentions-legales/
- group: docs
  title: ''
  type: APIReference
  url: https://origami-entreprises.fr/docs/api/
- group: auth
  href: https://artifacts.apis.io/origami-entreprises-fr/authentication/origami-entreprises-fr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/origami-entreprises-fr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/origami-entreprises-fr/security/origami-entreprises-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/origami-entreprises-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://origami-entreprises.fr/
created: '2026-11-20'
description: Origami Entreprises provides free access to French company data, allowing users to search among 28 million French enterprises by SIREN, SIRET, directors, financial statements, and legal announcements. The platform aggregates INSEE and INPI data, offering comprehensive information such as company identifiers, financial balances, and official filings, all available without charge.
image: https://origami-entreprises.fr/static/img/logo_origami.681d41173a96.svg
json_schemas:
- name: Cartographie
  property_count: 7
  slug: origami-entreprises-fr-cartographie
- name: CompanyAtAddress
  property_count: 11
  slug: origami-entreprises-fr-company-at-address
- name: DirigeantFiche
  property_count: 8
  slug: origami-entreprises-fr-dirigeant-fiche
- name: Document
  property_count: 7
  slug: origami-entreprises-fr-document
- name: Entreprise
  property_count: 65
  slug: origami-entreprises-fr-entreprise
- name: SuggestionsResponse
  property_count: 2
  slug: origami-entreprises-fr-suggestions-response
jsonld:
- class_count: 35
  name: Origami Entreprises Fr Context
  property_count: 282
  slug: origami-entreprises-fr-context
layout: provider
modified: '2026-11-20'
name: Origami Entreprises
nav: Providers
network: true
overview: 'Origami Entreprises publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Alertes (webhooks) API, Dirigeant API, Entreprise API, and 2 more. Tagged areas include Company, Data, French, and Business.


  The Origami Entreprises catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Origami Entreprises'' developer surface includes API reference, authentication, and 17 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Origami Entreprises API Rules
  rule_count: 62
  severity_counts:
    error: 55
    hint: 0
    info: 3
    warn: 4
  slug: origami-entreprises-fr-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 34.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.86
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 20.3
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 34.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Origami Entreprises Authentication
  slug: origami-entreprises-fr-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Origami Entreprises Domain Security
  slug: origami-entreprises-fr-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: get-suggestions
  slug: origami-entreprises-fr-get-suggestions
  url: https://artifacts.apis.io/origami-entreprises-fr/skills/origami-entreprises-fr-get-suggestions.md
slug: origami-entreprises-fr
tags:
- Company
- Data
- French
- Business
website: https://origami-entreprises.fr/
---
