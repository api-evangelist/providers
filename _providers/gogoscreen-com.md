---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 6
  name: GogoScreen Agentic Access
  operation_count: 71
  slug: gogoscreen-com-agentic-access
  summary_line: 71 operations · 38 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.gogoscreen.com/api/v1
  baseurl_source: declared
  description: Who the credential belongs to, and what the account is allowed to do.
  name: GogoScreen Account API
  slug: gogoscreen-com-account-api
- baseURL: https://api.gogoscreen.com/api/v1
  baseurl_source: declared
  description: Operations under `assistant`.
  name: GogoScreen Assistant API
  slug: gogoscreen-com-assistant-api
- baseURL: https://api.gogoscreen.com/api/v1
  baseurl_source: declared
  description: 'The fixed lists a caller chooses from: plans, voices, render options and marketing templates.'
  name: GogoScreen Catalog API
  slug: gogoscreen-com-catalog-api
- baseURL: https://api.gogoscreen.com/api/v1
  baseurl_source: declared
  description: 'API keys — creating, listing, rotating and revoking them. Dashboard credentials only: a key may not manage keys.'
  name: GogoScreen Keys API
  slug: gogoscreen-com-keys-api
- baseURL: https://api.gogoscreen.com/api/v1
  baseurl_source: declared
  description: 'Marketing videos generated from a scan of a website: sources, projects, revisions, generations and exports.'
  name: GogoScreen Marketing API
  slug: gogoscreen-com-marketing-api
- baseURL: https://api.gogoscreen.com/api/v1
  baseurl_source: declared
  description: Product walkthroughs recorded from a live website, and the seconds they spend.
  name: GogoScreen Renders API
  slug: gogoscreen-com-renders-api
- baseURL: https://api.gogoscreen.com/api/v1
  baseurl_source: declared
  description: The plan for a walkthrough, made and reviewed before any video is rendered.
  name: GogoScreen Storyboards API
  slug: gogoscreen-com-storyboards-api
- baseURL: https://api.gogoscreen.com/api/v1
  baseurl_source: declared
  description: Saved render settings, reusable across walkthroughs.
  name: GogoScreen Templates API
  slug: gogoscreen-com-templates-api
- baseURL: https://api.gogoscreen.com/api/v1
  baseurl_source: declared
  description: What this account has called, and how much of it.
  name: GogoScreen Usage API
  slug: gogoscreen-com-usage-api
- baseURL: https://api.gogoscreen.com/api/v1
  baseurl_source: declared
  description: Hearing a narration voice before spending seconds on one.
  name: GogoScreen Voices API
  slug: gogoscreen-com-voices-api
- baseURL: https://api.gogoscreen.com/api/v1
  baseurl_source: declared
  description: 'The account''s seconds: the balance, and every movement of it.'
  name: GogoScreen Wallet API
  slug: gogoscreen-com-wallet-api
- baseURL: https://api.gogoscreen.com/api/v1
  baseurl_source: declared
  description: Where this account's job events are delivered, and what happened to each delivery.
  name: GogoScreen Webhooks API
  slug: gogoscreen-com-webhooks-api
artifact_total: 24
asyncapis:
- description: ''
  name: Gogoscreen Com Webhooks
  slug: gogoscreen-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/gogoscreen-com/capabilities/gogoscreen-com-capability-edges.yml
  title: GogoScreen Business Capability Map
  type: CapabilityMap
  url: capabilities/gogoscreen-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gogoscreen-com/agentic-access/gogoscreen-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gogoscreen-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/gogoscreen-com/plans/gogoscreen-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gogoscreen-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gogoscreen-com/rules/gogoscreen-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gogoscreen-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gogoscreen-com/json-ld/gogoscreen-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gogoscreen-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gogoscreen-com/vocabulary/gogoscreen-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gogoscreen-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gogoscreen-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gogoscreen-com/asyncapi/gogoscreen-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gogoscreen-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/gogoscreen-com/data-model/gogoscreen-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gogoscreen-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/gogoscreen-com/changelog/gogoscreen-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gogoscreen-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/gogoscreen-com/conventions/gogoscreen-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gogoscreen-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/gogoscreen-com/conventions/gogoscreen-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gogoscreen-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/gogoscreen-com/authentication/gogoscreen-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gogoscreen-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/gogoscreen-com/errors/gogoscreen-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gogoscreen-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gogoscreen-com/conformance/gogoscreen-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gogoscreen-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gogoscreen-com/llms/gogoscreen-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gogoscreen-com-llms.txt
- group: other
  href: https://artifacts.apis.io/gogoscreen-com/hosts/gogoscreen-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gogoscreen-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gogoscreen-com/vendors/gogoscreen-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gogoscreen-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gogoscreen.com/terms
- group: operate
  title: ''
  type: Support
  url: https://gogoscreen.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gogoscreen.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://gogoscreen.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://gogoscreen.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.gogoscreen.com/dashboard/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://gogoscreen.com/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://gogoscreen.com/docs#quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://gogoscreen.com/docs/api
- group: auth
  href: https://artifacts.apis.io/gogoscreen-com/security/gogoscreen-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gogoscreen-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gogoscreen.com/
created: '2026-11-10'
description: 'gogoscreen-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://gogoscreen.com/og-image.png
jsonld:
- class_count: 3
  name: Gogoscreen Com Context
  property_count: 21
  slug: gogoscreen-com-context
layout: provider
modified: '2026-11-10'
name: GogoScreen
nav: Providers
network: true
overview: 'GogoScreen publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, Assistant API, Catalog API, and 9 more. Tagged areas include demo video, Web App, and Developers.


  The GogoScreen catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  GogoScreen''s developer surface includes changelog, authentication, support, pricing, documentation, getting-started guide, API reference, and 22 more developer resources.'
plans:
- name: GogoScreen Plans Pricing
  plan_count: 5
  slug: gogoscreen-com-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: GogoScreen API Rules
  rule_count: 73
  severity_counts:
    error: 68
    hint: 0
    info: 1
    warn: 4
  slug: gogoscreen-com-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 49.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.52
  coverage:
    artifact_dirs: 25
    catalog_earned: 52.8
    catalog_earned_first_party: 12.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 70.3
    developer_ergonomics: 55.2
    discoverability: 55.4
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/gogoscreen-com/gogoscreen-com-2026-12-08T212724.png
security:
- kind: authentication
  name: GogoScreen Authentication
  slug: gogoscreen-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: GogoScreen Domain Security
  slug: gogoscreen-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: gogoscreen-com-ask-assistant
  slug: gogoscreen-com-ask-assistant
  url: https://artifacts.apis.io/gogoscreen-com/skills/gogoscreen-com-ask-assistant.md
- name: gogoscreen-com-create-and-download-render
  slug: gogoscreen-com-create-and-download-render
  url: https://artifacts.apis.io/gogoscreen-com/skills/gogoscreen-com-create-and-download-render.md
- name: gogoscreen-com-create-and-manage-storyboard
  slug: gogoscreen-com-create-and-manage-storyboard
  url: https://artifacts.apis.io/gogoscreen-com/skills/gogoscreen-com-create-and-manage-storyboard.md
- name: gogoscreen-com-create-project-and-export
  slug: gogoscreen-com-create-project-and-export
  url: https://artifacts.apis.io/gogoscreen-com/skills/gogoscreen-com-create-project-and-export.md
- name: gogoscreen-com-webhook-management
  slug: gogoscreen-com-webhook-management
  url: https://artifacts.apis.io/gogoscreen-com/skills/gogoscreen-com-webhook-management.md
slug: gogoscreen-com
tags:
- demo video
- Web App
- Developers
website: https://gogoscreen.com/
---
