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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 49.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 5
  name: makefx Agentic Access
  operation_count: 67
  slug: makefx-app-agentic-access
  summary_line: 67 operations · 34 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://makefx.app
  baseurl_source: declared
  description: Quoted, generated and polled media assets inside an authorized space.
  name: makefx Asset API
  slug: makefx-app-asset-api
- baseURL: https://makefx.app
  baseurl_source: declared
  description: Browser sign-in with Google, sessions, and the apps a person has connected.
  name: makefx Auth API
  slug: makefx-app-auth-api
- baseURL: https://makefx.app
  baseurl_source: declared
  description: Manual labeled edges between active assets in an authorized space.
  name: makefx Link API
  slug: makefx-app-link-api
- baseURL: https://makefx.app
  baseurl_source: declared
  description: The model catalog and the inputs, references and prices it declares.
  name: makefx Models API
  slug: makefx-app-models-api
- baseURL: https://makefx.app
  baseurl_source: declared
  description: 'The OAuth 2.1 authorization server: discovery, client registration, consent and tokens.'
  name: makefx OAuth API
  slug: makefx-app-oauth-api
- baseURL: https://makefx.app
  baseurl_source: declared
  description: The P API from makefx — 1 operation(s) for p.
  name: makefx P API
  slug: makefx-app-p-api
- baseURL: https://makefx.app
  baseurl_source: declared
  description: The API index and health checks. Nothing here needs a token.
  name: makefx Service API
  slug: makefx-app-service-api
- baseURL: https://makefx.app
  baseurl_source: declared
  description: Account-scoped spaces available to the signed-in person.
  name: makefx Space API
  slug: makefx-app-space-api
- baseURL: https://makefx.app
  baseurl_source: declared
  description: The signed-in person's profile.
  name: makefx User API
  slug: makefx-app-user-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/makefx-app/capabilities/makefx-app-capability-edges.yml
  title: makefx Business Capability Map
  type: CapabilityMap
  url: capabilities/makefx-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/makefx-app/agentic-access/makefx-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/makefx-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/makefx-app/plans/makefx-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/makefx-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/makefx-app/rules/makefx-app-rules.yml
  title: ''
  type: Spectral
  url: rules/makefx-app-rules.yml
- group: design
  href: https://artifacts.apis.io/makefx-app/json-ld/makefx-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/makefx-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/makefx-app/vocabulary/makefx-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/makefx-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/makefx-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/makefx-app/data-model/makefx-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/makefx-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/makefx-app/cli/makefx-app-cli.yml
  title: ''
  type: CLI
  url: cli/makefx-app-cli.yml
- group: operate
  href: https://artifacts.apis.io/makefx-app/changelog/makefx-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/makefx-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/makefx-app/errors/makefx-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/makefx-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/makefx-app/conformance/makefx-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/makefx-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/makefx-app/llms/makefx-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/makefx-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/makefx-app/well-known/makefx-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/makefx-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/makefx-app/hosts/makefx-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/makefx-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/makefx-app/vendors/makefx-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/makefx-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/makefx-app/packages/makefx-app-packages.yml
  title: ''
  type: SDKs
  url: packages/makefx-app-packages.yml
- group: build
  href: https://artifacts.apis.io/makefx-app/packages/makefx-app-packages.yml
  title: ''
  type: Packages
  url: packages/makefx-app-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://makefx.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://makefx.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://makefx.app/pricing
- group: start
  title: ''
  type: Login
  url: https://makefx.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://makefx.app/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://makefx.app/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://makefx.app/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://makefx.app/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/makefx
- group: auth
  href: https://artifacts.apis.io/makefx-app/scopes/makefx-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/makefx-app-scopes.yml
- group: auth
  href: https://artifacts.apis.io/makefx-app/authentication/makefx-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/makefx-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/makefx-app/security/makefx-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makefx-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://makefx.app/
created: '2026-11-17'
description: MakeFX is a workshop platform that enables creators to generate finished media assets using AI agents. Users can sign in, create spaces, upload or generate assets, and purchase credits to pay per asset. The service provides an MCP endpoint, a web app, and a CLI that share the same spaces and assets. It is built openly, with a focus on transparent pricing, no subscription, and detailed privacy controls. Published by Aleksei Krasnoperov, MakeFX emphasizes user consent and revocable access for agents.
image: https://makefx.app/og-canvas.jpg
jsonld:
- class_count: 1
  name: Makefx App Context
  property_count: 4
  slug: makefx-app-context
layout: provider
modified: '2026-11-17'
name: makefx
nav: Providers
network: true
overview: 'makefx publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Asset API, Auth API, Link API, and 6 more. Tagged areas include Artificial Intelligence, Media, Platform, Creators, and Payments.


  The makefx catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  makefx''s developer surface includes CLI, changelog, pricing, documentation, getting-started guide, API reference, authentication, and 24 more developer resources.'
plans:
- name: makefx Plans Pricing
  plan_count: 2
  slug: makefx-app-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: makefx API Rules
  rule_count: 71
  severity_counts:
    error: 60
    hint: 0
    info: 2
    warn: 9
  slug: makefx-app-rules
scopes:
- name: makefx Scopes
  scope_count: 5
  slug: makefx-app-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 19.5
      score: 25.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.88
  coverage:
    artifact_dirs: 27
    catalog_earned: 55.8
    catalog_earned_first_party: 8.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 61.9
    developer_ergonomics: 66.9
    discoverability: 83.9
    operational_transparency: 19.0
  previous_composite: 54.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/makefx-app/makefx-app-2026-12-08T225835.png
security:
- kind: authentication
  name: makefx Authentication
  slug: makefx-app-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: makefx Domain Security
  slug: makefx-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: makefx-app-create-and-retrieve-space
  slug: makefx-app-create-and-retrieve-space
  url: https://artifacts.apis.io/makefx-app/skills/makefx-app-create-and-retrieve-space.md
- name: makefx-app-link-assets
  slug: makefx-app-link-assets
  url: https://artifacts.apis.io/makefx-app/skills/makefx-app-link-assets.md
- name: makefx-app-update-user-settings
  slug: makefx-app-update-user-settings
  url: https://artifacts.apis.io/makefx-app/skills/makefx-app-update-user-settings.md
slug: makefx-app
tags:
- Artificial Intelligence
- Media
- Platform
- Creators
- Payments
website: https://makefx.app/
---
