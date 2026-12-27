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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 1
  name: Tallio Agentic Access
  operation_count: 58
  slug: tallio-dev-agentic-access
  summary_line: 58 operations · 34 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://tallio.dev/api/v1
  baseurl_source: declared
  description: A merchant's credentials for one provider, in one mode.
  name: Tallio Connections API
  slug: tallio-dev-connections-api
- baseURL: https://tallio.dev/api/v1
  baseurl_source: declared
  description: Preview and issue fiscal documents.
  name: Tallio Documents API
  slug: tallio-dev-documents-api
- baseURL: https://tallio.dev/api/v1
  baseurl_source: declared
  description: What happened in your account, kept for polling and catching up.
  name: Tallio Events API
  slug: tallio-dev-events-api
- baseURL: https://tallio.dev/api/v1
  baseurl_source: declared
  description: The API key a request is made with.
  name: Tallio Keys API
  slug: tallio-dev-keys-api
- baseURL: https://tallio.dev/api/v1
  baseurl_source: declared
  description: Your requests to the API and the calls Tallio made to providers for you.
  name: Tallio Logs API
  slug: tallio-dev-logs-api
- baseURL: https://tallio.dev/api/v1
  baseurl_source: declared
  description: Check a VAT number against a public registry.
  name: Tallio Lookups API
  slug: tallio-dev-lookups-api
- baseURL: https://tallio.dev/api/v1
  baseurl_source: declared
  description: The businesses that issue documents under your account.
  name: Tallio Merchants API
  slug: tallio-dev-merchants-api
- baseURL: https://tallio.dev/api/v1
  baseurl_source: declared
  description: This API's own description.
  name: Tallio Meta API
  slug: tallio-dev-meta-api
- baseURL: https://tallio.dev/api/v1
  baseurl_source: declared
  description: Erase a customer's personal data when they ask.
  name: Tallio Privacy API
  slug: tallio-dev-privacy-api
- baseURL: https://tallio.dev/api/v1
  baseurl_source: declared
  description: 'Online stores: connecting one to Tallio, the orders it sends and the documents they become.'
  name: Tallio Stores API
  slug: tallio-dev-stores-api
- baseURL: https://tallio.dev/api/v1
  baseurl_source: declared
  description: Endpoints that receive your events, signed.
  name: Tallio Webhooks API
  slug: tallio-dev-webhooks-api
artifact_total: 19
asyncapis:
- description: ''
  name: Tallio Dev Webhooks
  slug: tallio-dev-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/tallio-dev/agentic-access/tallio-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tallio-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tallio-dev/plans/tallio-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tallio-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tallio-dev/rules/tallio-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/tallio-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/tallio-dev/json-ld/tallio-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tallio-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/tallio-dev/vocabulary/tallio-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tallio-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tallio-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tallio-dev/asyncapi/tallio-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tallio-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tallio-dev/data-model/tallio-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tallio-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/tallio-dev/conventions/tallio-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tallio-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/tallio-dev/conventions/tallio-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tallio-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tallio-dev/authentication/tallio-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tallio-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/tallio-dev/errors/tallio-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tallio-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tallio-dev/conformance/tallio-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tallio-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tallio-dev/llms/tallio-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tallio-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/tallio-dev/hosts/tallio-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tallio-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/tallio-dev/vendors/tallio-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tallio-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tallio.dev/terms
- group: auth
  title: ''
  type: Security
  url: https://tallio.dev/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tallio.dev/privacy
- group: start
  title: ''
  type: Login
  url: https://tallio.dev/dashboard/login
- group: auth
  href: https://artifacts.apis.io/tallio-dev/security/tallio-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tallio-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tallio.dev
- group: docs
  title: ''
  type: Documentation
  url: https://tallio.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://tallio.dev/api/v1/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://tallio.dev/pricing
created: '2026-12-09'
description: Tallio provides a unified API for e‑invoicing, allowing software to send a single document that Tallio routes through the merchant’s licensed e‑invoicing provider. Initially supporting Greece and France, it offers sandbox keys for testing, webhook notifications, and a comprehensive OpenAPI specification at https://tallio.dev/api/v1/openapi.json.
image: https://tallio.dev/opengraph-image.png
jsonld:
- class_count: 14
  name: Tallio Dev Context
  property_count: 74
  slug: tallio-dev-context
layout: provider
modified: '2026-12-09'
name: Tallio
nav: Providers
network: true
overview: 'Tallio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Connections API, Documents API, Events API, and 8 more. Tagged areas include E-Invoicing, Greece, France, tax authority, and Software Integration.


  The Tallio catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Tallio''s developer surface includes authentication, documentation, API reference, pricing, and 21 more developer resources.'
plans:
- name: Tallio Plans Pricing
  plan_count: 4
  slug: tallio-dev-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Tallio API Rules
  rule_count: 64
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 9
  slug: tallio-dev-rules
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.24
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 67.3
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    - greece
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
    - italy-southern-europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tallio Authentication
  slug: tallio-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Tallio Domain Security
  slug: tallio-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: archive-merchant
  slug: tallio-dev-archive-merchant
  url: https://artifacts.apis.io/tallio-dev/skills/tallio-dev-archive-merchant.md
slug: tallio-dev
tags:
- E-Invoicing
- Greece
- France
- tax authority
- Software Integration
- Sandbox
website: https://tallio.dev
---
