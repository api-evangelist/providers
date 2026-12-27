---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://vibekit.bot
  baseurl_source: declared
  description: VibeKit API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: VibeKit API
  slug: vibekit-bot-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/vibekit-bot/plans/vibekit-bot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vibekit-bot-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vibekit-bot/rules/vibekit-bot-rules.yml
  title: ''
  type: Spectral
  url: rules/vibekit-bot-rules.yml
- group: design
  href: https://artifacts.apis.io/vibekit-bot/json-ld/vibekit-bot-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vibekit-bot-context.jsonld
- group: design
  href: https://artifacts.apis.io/vibekit-bot/vocabulary/vibekit-bot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vibekit-bot-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vibekit-bot/data-model/vibekit-bot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vibekit-bot-data-model.yml
- group: build
  href: https://artifacts.apis.io/vibekit-bot/cli/vibekit-bot-cli.yml
  title: ''
  type: CLI
  url: cli/vibekit-bot-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://vibekit.bot/terms
- group: auth
  href: https://artifacts.apis.io/vibekit-bot/authentication/vibekit-bot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vibekit-bot-authentication.yml
- group: design
  href: https://artifacts.apis.io/vibekit-bot/conformance/vibekit-bot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vibekit-bot-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vibekit-bot/llms/vibekit-bot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vibekit-bot-llms.txt
- group: auth
  href: https://artifacts.apis.io/vibekit-bot/well-known/vibekit-bot-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vibekit-bot-security.txt
- group: auth
  href: https://artifacts.apis.io/vibekit-bot/well-known/vibekit-bot-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vibekit-bot-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/vibekit-bot/well-known/vibekit-bot-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vibekit-bot-api-security.txt
- group: agent
  href: https://artifacts.apis.io/vibekit-bot/well-known/vibekit-bot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vibekit-bot-well-known.yml
- group: other
  href: https://artifacts.apis.io/vibekit-bot/hosts/vibekit-bot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vibekit-bot-hosts.yml
- group: other
  href: https://artifacts.apis.io/vibekit-bot/vendors/vibekit-bot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vibekit-bot-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vibekit.bot/byok-ai-agent
- group: auth
  href: https://artifacts.apis.io/vibekit-bot/security/vibekit-bot-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vibekit-bot-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vibekit-bot/security/vibekit-bot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vibekit-bot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vibekit.bot/
- group: company
  title: ''
  type: Blog
  url: https://vibekit.bot/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vibekit.bot
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/609NFT
- group: start
  title: ''
  type: Login
  url: https://app.vibekit.bot/
- group: commercial
  title: ''
  type: Pricing
  url: https://vibekit.bot/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vibekit.bot/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.vibekit.bot
- group: operate
  title: ''
  type: StatusPage
  url: https://vibekit.bot/status
- group: operate
  title: ''
  type: Support
  url: https://vibekit.bot/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vibekit.bot/terms
coverage:
  checked: '2026-11-28'
  detail: Documentation is publicly accessible but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be found.
  evidence:
  - status: 200
    url: https://docs.vibekit.bot/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: VibeKit provides AI‑powered development tools that let users create, customize, and deploy AI agents and bots. The platform offers a REST API, CLI, and web dashboard for managing models, datasets, and deployments. It includes features such as model fine‑tuning, prompt engineering, usage analytics, and secure multi‑tenant isolation. VibeKit targets developers, enterprises, and hobbyists building AI‑driven applications, offering flexible pricing and extensive documentation.
image: https://vibekit.bot/public/og-vibekit.png
json_schemas:
- name: PostAuthConnectEmailResponse
  property_count: 3
  slug: vibekit-bot-post-auth-connect-email-response
- name: PostAuthRegisterResponse
  property_count: 4
  slug: vibekit-bot-post-auth-register-response
- name: PostHostingAppIdCollaboratorsRequest
  property_count: 2
  slug: vibekit-bot-post-hosting-app-id-collaborators-request
- name: PostHostingAppsRequest
  property_count: 2
  slug: vibekit-bot-post-hosting-apps-request
- name: PostHostingDeployRequest
  property_count: 3
  slug: vibekit-bot-post-hosting-deploy-request
- name: PutHostingAppIdAgentCharacterRequest
  property_count: 3
  slug: vibekit-bot-put-hosting-app-id-agent-character-request
jsonld:
- class_count: 61
  name: Vibekit Bot Context
  property_count: 42
  slug: vibekit-bot-context
layout: provider
modified: '2026-11-28'
name: VibeKit
nav: Providers
network: true
overview: 'VibeKit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Development, Bots, and Platform.


  The VibeKit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VibeKit''s developer surface includes CLI, authentication, getting-started guide, engineering blog, documentation, pricing, signup flow, and 23 more developer resources.'
plans:
- name: VibeKit Plans Pricing
  plan_count: 1
  slug: vibekit-bot-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: VibeKit API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: vibekit-bot-rules
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 43.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.79
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: VibeKit Authentication
  slug: vibekit-bot-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: VibeKit Domain Security
  slug: vibekit-bot-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: VibeKit Vulnerability Disclosure
  slug: vibekit-bot-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vibekit-bot
tags:
- Artificial Intelligence
- Development
- Bots
- Platform
website: https://vibekit.bot/
---
