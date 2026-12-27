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
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: MultiLocale Agentic Access
  operation_count: 14
  slug: multilocale-com-agentic-access
  summary_line: 14 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.multilocale.com
  baseurl_source: declared
  description: The Phrases API from MultiLocale — 3 operation(s) for phrases.
  name: MultiLocale Phrases API
  slug: multilocale-com-phrases-api
- baseURL: https://api.multilocale.com
  baseurl_source: declared
  description: The Projects API from MultiLocale — 3 operation(s) for projects.
  name: MultiLocale Projects API
  slug: multilocale-com-projects-api
- baseURL: https://api.multilocale.com
  baseurl_source: declared
  description: The Sandbox API from MultiLocale — 3 operation(s) for sandbox.
  name: MultiLocale Sandbox API
  slug: multilocale-com-sandbox-api
artifact_total: 15
asyncapis:
- description: ''
  name: Multilocale Com Webhooks
  slug: multilocale-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/multilocale-com/agentic-access/multilocale-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/multilocale-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/multilocale-com/plans/multilocale-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/multilocale-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/multilocale-com/rules/multilocale-com-rules.yml
  title: ''
  type: Spectral
  url: rules/multilocale-com-rules.yml
- group: design
  href: https://artifacts.apis.io/multilocale-com/json-ld/multilocale-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/multilocale-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/multilocale-com/vocabulary/multilocale-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/multilocale-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/multilocale-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/multilocale-com/asyncapi/multilocale-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/multilocale-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/multilocale-com/data-model/multilocale-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/multilocale-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/multilocale-com/cli/multilocale-com-cli.yml
  title: ''
  type: CLI
  url: cli/multilocale-com-cli.yml
- group: design
  href: https://artifacts.apis.io/multilocale-com/conventions/multilocale-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/multilocale-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/multilocale-com/conventions/multilocale-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/multilocale-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/multilocale-com/authentication/multilocale-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/multilocale-com-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.multilocale.com/docs/api/versioning/
- group: design
  href: https://artifacts.apis.io/multilocale-com/lifecycle/multilocale-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/multilocale-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/multilocale-com/errors/multilocale-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/multilocale-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/multilocale-com/conformance/multilocale-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/multilocale-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/multilocale-com/llms/multilocale-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/multilocale-com-llms.txt
- group: other
  href: https://artifacts.apis.io/multilocale-com/a2a/multilocale-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/multilocale-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/multilocale-com/well-known/multilocale-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/multilocale-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/multilocale-com/hosts/multilocale-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/multilocale-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/multilocale-com/vendors/multilocale-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/multilocale-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.multilocale.com/integrations/webhooks/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.multilocale.com/en/terms-and-conditions/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.multilocale.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.multilocale.com/en/privacy-policy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.multilocale.com</span
- group: auth
  href: https://artifacts.apis.io/multilocale-com/scopes/multilocale-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/multilocale-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/multilocale-com/security/multilocale-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/multilocale-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://multilocale.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.multilocale.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.multilocale.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.multilocale.com/docs/cli/getting-started/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.multilocale.com/en/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.multilocale.com/blog/en/
- group: operate
  title: ''
  type: Support
  url: https://www.multilocale.com/contact/
created: '2026-11-18'
description: MultiLocale provides a translation and localization platform that helps developers manage translation files for native and web applications. It offers a REST API, CLI, MCP server, and SDKs to automate translation workflows, create scoped keys, and handle webhooks for event notifications. The service supports multiple languages, offers pricing plans, and includes tools like locale code converters and hreflang tag generators.
image: https://www.imagelato.com/images/favicon-multilocale-c6319bc2.svg
json_schemas:
- name: PhrasePage
  property_count: 2
  slug: multilocale-com-phrase-page
- name: Phrase
  property_count: 4
  slug: multilocale-com-phrase
- name: Project
  property_count: 2
  slug: multilocale-com-project
jsonld:
- class_count: 4
  name: Multilocale Com Context
  property_count: 11
  slug: multilocale-com-context
layout: provider
modified: '2026-11-18'
name: MultiLocale
nav: Providers
network: true
overview: 'MultiLocale publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Phrases API, Projects API, and Sandbox API. Tagged areas include Localization, Translation, Developer Tools, and Software-as-a-Service.


  The MultiLocale catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  MultiLocale''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 28 more developer resources.'
plans:
- name: MultiLocale Plans Pricing
  plan_count: 3
  slug: multilocale-com-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: MultiLocale API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 3
    warn: 1
  slug: multilocale-com-rules
scopes:
- name: MultiLocale Scopes
  scope_count: 5
  slug: multilocale-com-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: strong
  composite: 60.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 55.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.03
  coverage:
    artifact_dirs: 29
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 70.9
    developer_ergonomics: 66.7
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: MultiLocale Authentication
  slug: multilocale-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: MultiLocale Domain Security
  slug: multilocale-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: multilocale-com-operations
  slug: multilocale-com-operations
  url: https://artifacts.apis.io/multilocale-com/skills/multilocale-com-operations.md
slug: multilocale-com
tags:
- Localization
- Translation
- Developer Tools
- Software-as-a-Service
website: https://multilocale.com/
---
