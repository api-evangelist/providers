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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Lettrove Agentic Access
  operation_count: 6
  slug: lettrove-com-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.lettrove.com
  baseurl_source: declared
  description: Called by your server with its secret key.
  name: Lettrove Server API
  slug: lettrove-com-server-api-api
- baseURL: https://api.lettrove.com
  baseurl_source: declared
  description: Sent by Lettrove to the URL you set on the project. Each is signed; a retry has the same `id`.
  name: Lettrove Webhooks API
  slug: lettrove-com-webhooks-api
artifact_total: 15
asyncapis:
- description: ''
  name: Lettrove Com Webhooks
  slug: lettrove-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/lettrove-com/agentic-access/lettrove-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lettrove-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lettrove-com/rules/lettrove-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lettrove-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lettrove-com/json-ld/lettrove-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lettrove-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lettrove-com/vocabulary/lettrove-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lettrove-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lettrove-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lettrove-com/asyncapi/lettrove-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lettrove-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/lettrove-com/data-model/lettrove-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lettrove-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/lettrove-com/authentication/lettrove-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lettrove-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/lettrove-com/errors/lettrove-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lettrove-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lettrove-com/conformance/lettrove-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lettrove-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lettrove-com/llms/lettrove-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lettrove-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/lettrove-com/well-known/lettrove-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lettrove-com-security.txt
- group: agent
  href: https://artifacts.apis.io/lettrove-com/well-known/lettrove-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lettrove-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lettrove-com/hosts/lettrove-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lettrove-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lettrove-com/vendors/lettrove-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lettrove-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lettrove.com/terms
- group: auth
  title: ''
  type: Security
  url: https://lettrove.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lettrove.com/privacy
- group: start
  title: ''
  type: Login
  url: https://lettrove.com/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.lettrove.com/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lettrove.com/docs/get-started/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lettrove.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.lettrove.com`
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lettrove.com/docs/server/server-api.md
- group: auth
  href: https://artifacts.apis.io/lettrove-com/security/lettrove-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lettrove-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lettrove-com/security/lettrove-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lettrove-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lettrove.com/
created: '2026-11-15'
description: Lettrove is an AI‑powered email builder that lets users create, edit and send email campaigns collaboratively on a shared canvas. The platform combines a visual drag‑and‑drop editor with large language model assistance, enabling automatic copy generation, design suggestions, and real‑time teamwork. It targets marketers, developers and businesses seeking fast, personalized email creation without coding.
image: https://lettrove.com/opengraph-image.png?opengraph-image.0v6en1vkw9l3v.png
json_schemas:
- name: Design
  property_count: 7
  slug: lettrove-com-design
- name: ExportRequest
  property_count: 5
  slug: lettrove-com-export-request
- name: As a file
  property_count: 11
  slug: lettrove-com-file-export
- name: As HTML
  property_count: 14
  slug: lettrove-com-html-export
- name: Rendered
  property_count: 11
  slug: lettrove-com-rendered
- name: TokenRequest
  property_count: 3
  slug: lettrove-com-token-request
jsonld:
- class_count: 15
  name: Lettrove Com Context
  property_count: 44
  slug: lettrove-com-context
layout: provider
modified: '2026-11-15'
name: Lettrove
nav: Providers
network: true
overview: 'Lettrove publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Server API and Webhooks API. Tagged areas include Company, Artificial Intelligence, Email, Marketing, and Collaboration.


  The Lettrove catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Lettrove''s developer surface includes authentication, changelog, getting-started guide, documentation, API reference, and 22 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Lettrove API Rules
  rule_count: 73
  severity_counts:
    error: 69
    hint: 0
    info: 1
    warn: 3
  slug: lettrove-com-rules
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.07
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 76.7
    developer_ergonomics: 50.5
    discoverability: 83.9
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.1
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
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lettrove-com/lettrove-com-2026-12-08T224458.png
security:
- kind: authentication
  name: Lettrove Authentication
  slug: lettrove-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Lettrove Domain Security
  slug: lettrove-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lettrove Vulnerability Disclosure
  slug: lettrove-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lettrove-com
tags:
- Company
- Artificial Intelligence
- Email
- Marketing
- Collaboration
website: https://lettrove.com/
---
