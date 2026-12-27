---
access_model:
  confidence: high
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
  - rate-limits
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 1
  name: ScriptGrain Agentic Access
  operation_count: 48
  slug: scriptgrain-com-agentic-access
  summary_line: 48 operations · 32 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://auth.scriptgrain.com/functions/v1/api-v1
  baseurl_source: declared
  description: Subscription state and Stripe-hosted links. Never plan-gated; nothing here moves money through the API.
  name: ScriptGrain Billing API
  slug: scriptgrain-com-billing-api
- baseURL: https://auth.scriptgrain.com/functions/v1/api-v1
  baseurl_source: declared
  description: A brand profile built from a public website.
  name: ScriptGrain Brand voice API
  slug: scriptgrain-com-brand-voice-api
- baseURL: https://auth.scriptgrain.com/functions/v1/api-v1
  baseurl_source: declared
  description: Saved briefs to start the next piece from.
  name: ScriptGrain Brief templates API
  slug: scriptgrain-com-brief-templates-api
- baseURL: https://auth.scriptgrain.com/functions/v1/api-v1
  baseurl_source: declared
  description: Company and product context that grounds a draft in real facts.
  name: ScriptGrain Companies API
  slug: scriptgrain-com-companies-api
- baseURL: https://auth.scriptgrain.com/functions/v1/api-v1
  baseurl_source: declared
  description: The API's own index of its routes.
  name: ScriptGrain Discovery API
  slug: scriptgrain-com-discovery-api
- baseURL: https://auth.scriptgrain.com/functions/v1/api-v1
  baseurl_source: declared
  description: Keyless sessions for agents whose person has no account yet.
  name: ScriptGrain Guest sessions API
  slug: scriptgrain-com-guest-sessions-api
- baseURL: https://auth.scriptgrain.com/functions/v1/api-v1
  baseurl_source: declared
  description: Background jobs for long drafts, polish and humanize.
  name: ScriptGrain Jobs API
  slug: scriptgrain-com-jobs-api
- baseURL: https://auth.scriptgrain.com/functions/v1/api-v1
  baseurl_source: declared
  description: Rewrite a public page's copy in a profile's voice, block by block (paid plans).
  name: ScriptGrain Page rewrite API
  slug: scriptgrain-com-page-rewrite-api
- baseURL: https://auth.scriptgrain.com/functions/v1/api-v1
  baseurl_source: declared
  description: Voice profiles, built from a person's or brand's own writing. Each one is the 45-attribute object every other endpoint reads.
  name: ScriptGrain Profiles API
  slug: scriptgrain-com-profiles-api
- baseURL: https://auth.scriptgrain.com/functions/v1/api-v1
  baseurl_source: declared
  description: Free measurements of any text, against a profile or with none.
  name: ScriptGrain Scoring API
  slug: scriptgrain-com-scoring-api
- baseURL: https://auth.scriptgrain.com/functions/v1/api-v1
  baseurl_source: declared
  description: A profile's memory of the ideas, claims, stories and frameworks its writing has covered.
  name: ScriptGrain Voice Brain API
  slug: scriptgrain-com-voice-brain-api
- baseURL: https://auth.scriptgrain.com/functions/v1/api-v1
  baseurl_source: declared
  description: Monthly drift checks on published pages, against a profile (paid plans).
  name: ScriptGrain Voice monitor API
  slug: scriptgrain-com-voice-monitor-api
- baseURL: https://auth.scriptgrain.com/functions/v1/api-v1
  baseurl_source: declared
  description: Outlines, drafts, polish, humanize, history, edits and draft versions.
  name: ScriptGrain Writing API
  slug: scriptgrain-com-writing-api
artifact_total: 31
common:
- group: other
  href: https://artifacts.apis.io/scriptgrain-com/capabilities/scriptgrain-com-capability-edges.yml
  title: ScriptGrain Business Capability Map
  type: CapabilityMap
  url: capabilities/scriptgrain-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scriptgrain-com/agentic-access/scriptgrain-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scriptgrain-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/scriptgrain-com/rate-limits/scriptgrain-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scriptgrain-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scriptgrain-com/plans/scriptgrain-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scriptgrain-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scriptgrain-com/rules/scriptgrain-com-rules.yml
  title: ''
  type: Spectral
  url: rules/scriptgrain-com-rules.yml
- group: design
  href: https://artifacts.apis.io/scriptgrain-com/json-ld/scriptgrain-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scriptgrain-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/scriptgrain-com/vocabulary/scriptgrain-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scriptgrain-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scriptgrain-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scriptgrain-com/data-model/scriptgrain-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scriptgrain-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/scriptgrain-com/changelog/scriptgrain-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scriptgrain-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/scriptgrain-com/conventions/scriptgrain-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/scriptgrain-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/scriptgrain-com/conventions/scriptgrain-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scriptgrain-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://scriptgrain.com/trust
- group: auth
  href: https://artifacts.apis.io/scriptgrain-com/authentication/scriptgrain-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scriptgrain-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/scriptgrain-com/errors/scriptgrain-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scriptgrain-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scriptgrain-com/conformance/scriptgrain-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scriptgrain-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scriptgrain-com/llms/scriptgrain-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scriptgrain-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/scriptgrain-com/well-known/scriptgrain-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scriptgrain-com-security.txt
- group: agent
  href: https://artifacts.apis.io/scriptgrain-com/well-known/scriptgrain-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scriptgrain-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scriptgrain-com/hosts/scriptgrain-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scriptgrain-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scriptgrain-com/vendors/scriptgrain-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scriptgrain-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/scriptgrain-com/packages/scriptgrain-com-packages.yml
  title: ''
  type: SDKs
  url: packages/scriptgrain-com-packages.yml
- group: build
  href: https://artifacts.apis.io/scriptgrain-com/packages/scriptgrain-com-packages.yml
  title: ''
  type: Packages
  url: packages/scriptgrain-com-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://scriptgrain.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scriptgrain.com/terms
- group: operate
  title: ''
  type: Support
  url: https://scriptgrain.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scriptgrain.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://scriptgrain.com/docs/mcp.md
- group: operate
  title: ''
  type: ChangeLog
  url: https://scriptgrain.com/whats-new
- group: company
  title: ''
  type: Blog
  url: https://scriptgrain.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://scriptgrain.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://scriptgrain.com/docs/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://scriptgrain.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/scriptgrain-com/security/scriptgrain-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scriptgrain-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scriptgrain-com/security/scriptgrain-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scriptgrain-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scriptgrain.com/
created: '2026-11-23'
description: ScriptGrain provides AI-powered writing tools that create content in a user’s unique voice. Users can generate drafts, blog posts, emails, and social media copy that match their personal style, with support for integrations like ChatGPT and Claude. The platform offers a free tier with one voice profile and draft, and paid plans with additional voices, tools, and API access for developers.
image: https://scriptgrain.com/og-image.png
json_schemas:
- name: Company
  property_count: 13
  slug: scriptgrain-com-company
- name: GenerationStreamFrame
  property_count: 0
  slug: scriptgrain-com-generation-stream-frame
- name: MemorySummary
  property_count: 10
  slug: scriptgrain-com-memory-summary
- name: NoveltyResponse
  property_count: 12
  slug: scriptgrain-com-novelty-response
- name: OutlineRequest
  property_count: 10
  slug: scriptgrain-com-outline-request
- name: ProfileDetail
  property_count: 13
  slug: scriptgrain-com-profile-detail
jsonld:
- class_count: 87
  name: Scriptgrain Com Context
  property_count: 232
  slug: scriptgrain-com-context
layout: provider
modified: '2026-11-23'
name: ScriptGrain
nav: Providers
network: true
overview: 'ScriptGrain publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Billing API, Brand voice API, Brief templates API, and 10 more. Tagged areas include Artificial Intelligence, Writing, Voice, Content Generation, and Software-as-a-Service.


  The ScriptGrain catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ScriptGrain''s developer surface includes changelog, authentication, support, documentation, engineering blog, pricing, getting-started guide, and 29 more developer resources.'
plans:
- name: ScriptGrain Plans Pricing
  plan_count: 9
  slug: scriptgrain-com-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 4
  name: ScriptGrain Rate Limits
  slug: scriptgrain-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: ScriptGrain API Rules
  rule_count: 76
  severity_counts:
    error: 65
    hint: 0
    info: 2
    warn: 9
  slug: scriptgrain-com-rules
score:
  band: strong
  composite: 64.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.55
      facet: regulatory
      mean: 15.1
      score: 32.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 61.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.2
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 77.0
    developer_ergonomics: 55.2
    discoverability: 83.9
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: ScriptGrain Authentication
  slug: scriptgrain-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ScriptGrain Domain Security
  slug: scriptgrain-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ScriptGrain Vulnerability Disclosure
  slug: scriptgrain-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: scriptgrain-com-billing-portal
  slug: scriptgrain-com-billing-portal
  url: https://artifacts.apis.io/scriptgrain-com/skills/scriptgrain-com-billing-portal.md
- name: scriptgrain-com-create-get-list-profiles
  slug: scriptgrain-com-create-get-list-profiles
  url: https://artifacts.apis.io/scriptgrain-com/skills/scriptgrain-com-create-get-list-profiles.md
- name: scriptgrain-com-guest-session-flow
  slug: scriptgrain-com-guest-session-flow
  url: https://artifacts.apis.io/scriptgrain-com/skills/scriptgrain-com-guest-session-flow.md
- name: scriptgrain-com-manage-job
  slug: scriptgrain-com-manage-job
  url: https://artifacts.apis.io/scriptgrain-com/skills/scriptgrain-com-manage-job.md
slug: scriptgrain-com
tags:
- Artificial Intelligence
- Writing
- Voice
- Content Generation
- Software-as-a-Service
website: https://scriptgrain.com/
---
