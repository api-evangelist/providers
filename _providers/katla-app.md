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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: deployed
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
    operation_distinctiveness: false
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
  score: 35.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Katla provides a REST API for cookie consent management, documented at https://docs.katla.app. No OpenAPI spec was found.
  name: Katla API
  slug: api
- baseURL: https://api.katla.app
  baseurl_source: declared
  description: 'Katla API as documented publicly: 17 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Katla API
  slug: katla-app-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/katla-app/plans/katla-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/katla-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/katla-app/rules/katla-app-rules.yml
  title: ''
  type: Spectral
  url: rules/katla-app-rules.yml
- group: design
  href: https://artifacts.apis.io/katla-app/json-ld/katla-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/katla-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/katla-app/vocabulary/katla-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/katla-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/katla-app/data-model/katla-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/katla-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/katla-app/cli/katla-app-cli.yml
  title: ''
  type: CLI
  url: cli/katla-app-cli.yml
- group: design
  href: https://artifacts.apis.io/katla-app/conformance/katla-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/katla-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/katla-app/llms/katla-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/katla-app-llms.txt
- group: other
  href: https://artifacts.apis.io/katla-app/a2a/katla-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/katla-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/katla-app/well-known/katla-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/katla-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/katla-app/hosts/katla-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/katla-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/katla-app/vendors/katla-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/katla-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/katla-app/packages/katla-app-packages.yml
  title: ''
  type: SDKs
  url: packages/katla-app-packages.yml
- group: build
  href: https://artifacts.apis.io/katla-app/packages/katla-app-packages.yml
  title: ''
  type: Packages
  url: packages/katla-app-packages.yml
- group: start
  title: ''
  type: Login
  url: https://katla.app/auth/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.katla.app\
- group: auth
  href: https://artifacts.apis.io/katla-app/security/katla-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/katla-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://katla.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.katla.app/
- group: docs
  title: ''
  type: APIReference
  url: https://api.katla.app/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.katla.app/quickstart
- group: company
  title: ''
  type: Blog
  url: https://katla.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://katla.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://katla.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://katla.app/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://katla.app/contact
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.katla.app/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.katla.app/.well-known/skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.katla.app/mcp
  - status: 401
    url: https://api.katla.app/mcp
  - status: 200
    url: https://katla.app/
  reason: partner-login
  state: gated
created: '2026-11-13'
description: Katla provides AI‑first cookie consent solutions that scan websites, classify cookies, and offer consent management via a lightweight banner, REST API, SDKs, and CLI. Hosted in the EU, it supports GDPR, CCPA and DMA compliance, offering free and paid plans for developers and businesses. The platform includes tools for cookie checking, consent‑mode verification, and compliance enforcement, with documentation at docs.katla.app and a public MCP server.
image: https://katla.app/site_i18n/en/opengraph-image?52107277ab243275
json_schemas:
- name: PostTeamsRequest
  property_count: 4
  slug: katla-app-post-teams-request
- name: PostTeamsTeamidServiceAccountsRequest
  property_count: 4
  slug: katla-app-post-teams-teamid-service-accounts-request
- name: PostTeamsTeamidServiceAccountsResponse
  property_count: 3
  slug: katla-app-post-teams-teamid-service-accounts-response
- name: PostTeamsTeamidServiceAccountsServiceaccountidKeysRequest
  property_count: 1
  slug: katla-app-post-teams-teamid-service-accounts-serviceaccountid-keys-request
jsonld:
- class_count: 4
  name: Katla App Context
  property_count: 7
  slug: katla-app-context
layout: provider
modified: '2026-11-13'
name: Katla
nav: Providers
network: true
overview: 'Katla is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Cookie Consent, Privacy, and Compliance.


  The Katla catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Katla''s developer surface includes CLI, documentation, API reference, getting-started guide, engineering blog, pricing, support, and 21 more developer resources.'
plans:
- name: Katla Plans Pricing
  plan_count: 5
  slug: katla-app-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Katla API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: katla-app-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 39.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.1
  coverage:
    artifact_dirs: 23
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 23.1
    developer_ergonomics: 62.1
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.1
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/katla-app/katla-app-2026-12-08T222510.png
security:
- kind: domain-security
  name: Katla Domain Security
  slug: katla-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: katla-app
tags:
- Company
- Artificial Intelligence
- Cookie Consent
- Privacy
- Compliance
website: https://katla.app/
---
