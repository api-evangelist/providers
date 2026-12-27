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
  dimensions:
    agent_card: false
    agent_skills: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Folio, an open-source team wiki platform.
  name: Folio API
  slug: folio-api
- baseURL: https://demo.foliowiki.online
  baseurl_source: declared
  description: 'Folio API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Folio API
  slug: foliowiki-online-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/foliowiki-online/rules/foliowiki-online-rules.yml
  title: ''
  type: Spectral
  url: rules/foliowiki-online-rules.yml
- group: design
  href: https://artifacts.apis.io/foliowiki-online/json-ld/foliowiki-online-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/foliowiki-online-context.jsonld
- group: design
  href: https://artifacts.apis.io/foliowiki-online/vocabulary/foliowiki-online-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/foliowiki-online-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/foliowiki-online/data-model/foliowiki-online-data-model.yml
  title: ''
  type: DataModel
  url: data-model/foliowiki-online-data-model.yml
- group: auth
  href: https://artifacts.apis.io/foliowiki-online/authentication/foliowiki-online-authentication.yml
  title: ''
  type: Authentication
  url: authentication/foliowiki-online-authentication.yml
- group: design
  href: https://artifacts.apis.io/foliowiki-online/conformance/foliowiki-online-conformance.yml
  title: ''
  type: Conformance
  url: conformance/foliowiki-online-conformance.yml
- group: agent
  href: https://artifacts.apis.io/foliowiki-online/llms/foliowiki-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foliowiki-online-llms.txt
- group: agent
  href: https://artifacts.apis.io/foliowiki-online/well-known/foliowiki-online-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foliowiki-online-well-known.yml
- group: other
  href: https://artifacts.apis.io/foliowiki-online/hosts/foliowiki-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foliowiki-online-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foliowiki.online/terms/
- group: operate
  title: ''
  type: Support
  url: https://foliowiki.online/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foliowiki.online/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://foliowiki.online/guides/
- group: operate
  title: ''
  type: ChangeLog
  url: https://foliowiki.online/blog/tag/releases/
- group: company
  title: ''
  type: Blog
  url: https://foliowiki.online/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://foliowiki.online/templates/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://foliowiki.online/templates/onboarding-checklist/
- group: auth
  href: https://artifacts.apis.io/foliowiki-online/security/foliowiki-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foliowiki-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foliowiki.online/
coverage:
  checked: '2026-11-08'
  detail: The provider's documentation page contains only HTML without a downloadable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec.
  evidence:
  - status: 200
    url: https://foliowiki.online/templates/api-reference/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: 'Folio is an open-source (MIT) Confluence and Notion alternative: a self‑hosted team wiki in Git with live editing, tables, AI agents and public sites. It offers a Docker‑based deployment, AI‑assisted editing, and the ability to publish spaces as public websites or on custom domains. The project includes a demo instance, extensive documentation, and integrations with popular AI services.'
image: https://foliowiki.online/og/home.png
json_schemas:
- name: GetV1ResourcesIdResponse
  property_count: 2
  slug: foliowiki-online-get-v1-resources-id-response
- name: PutV1MeQuietHoursRequest
  property_count: 5
  slug: foliowiki-online-put-v1-me-quiet-hours-request
- name: PutV1MeQuietHoursResponse
  property_count: 1
  slug: foliowiki-online-put-v1-me-quiet-hours-response
jsonld:
- class_count: 3
  name: Foliowiki Online Context
  property_count: 8
  slug: foliowiki-online-context
layout: provider
modified: '2026-11-08'
name: Folio
nav: Providers
network: true
overview: 'Folio is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Wiki, Documentation, Open Source, Self-Hosted, and Git-based.


  The Folio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Folio''s developer surface includes authentication, support, documentation, changelog, engineering blog, API reference, getting-started guide, and 12 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Folio API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: foliowiki-online-rules
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 17.9
      score: 18.7
      weight: 0.15
    base: 29.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.72
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 46.5
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 29.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foliowiki-online/foliowiki-online-2026-12-08T210331.png
security:
- kind: authentication
  name: Folio Authentication
  slug: foliowiki-online-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Folio Domain Security
  slug: foliowiki-online-domain-security
  summary_line: TLSv1.3 · DMARC
slug: foliowiki-online
tags:
- Wiki
- Documentation
- Open Source
- Self-Hosted
- Git-based
- Collaboration
- AI Assistant
- Docs as Code
website: https://foliowiki.online/
---
