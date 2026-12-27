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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 374
  human_in_the_loop: 12
  name: Vicem Agentic Access
  operation_count: 572
  slug: vicem-ai-agentic-access
  summary_line: 572 operations · 374 acting · 12 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.vicem.ai
  baseurl_source: declared
  description: Close and delete the account (step-up), devices and sessions, support (R21-W6).
  name: Vicem Account API
  slug: vicem-ai-account-api
- baseURL: https://api.vicem.ai
  baseurl_source: declared
  description: Invite links and redemption.
  name: Vicem Invites API
  slug: vicem-ai-invites-api
- baseURL: https://api.vicem.ai
  baseurl_source: declared
  description: 'First-run flow: handle, number, Stage 1 interview.'
  name: Vicem Onboarding API
  slug: vicem-ai-onboarding-api
- baseURL: https://api.vicem.ai
  baseurl_source: declared
  description: The owner account, public profile, handle, Mind blocks and facts, controls.
  name: Vicem Owner API
  slug: vicem-ai-owner-api
- baseURL: https://api.vicem.ai
  baseurl_source: declared
  description: Signed caller receipts and published Ledger verification keys (D3).
  name: Vicem Receipts API
  slug: vicem-ai-receipts-api
- baseURL: https://api.vicem.ai
  baseurl_source: declared
  description: Owner settings, notification preferences, photos, analytics events.
  name: Vicem Settings API
  slug: vicem-ai-settings-api
- baseURL: https://api.vicem.ai
  baseurl_source: declared
  description: Owner status checks and the public status page.
  name: Vicem Status API
  slug: vicem-ai-status-api
- baseURL: https://api.vicem.ai
  baseurl_source: declared
  description: Today, Needs you, asks (approvals bound to the payload hash), teach-backs, Why? traces.
  name: Vicem Today API
  slug: vicem-ai-today-api
- baseURL: https://api.vicem.ai
  baseurl_source: declared
  description: Plans, billing self-serve and upgrade offers.
  name: Vicem Upgrade API
  slug: vicem-ai-upgrade-api
- baseURL: https://api.vicem.ai
  baseurl_source: declared
  description: Consented contact voiceprints (D-0030, D-0033).
  name: Vicem Voiceprints API
  slug: vicem-ai-voiceprints-api
- baseURL: https://api.vicem.ai
  baseurl_source: declared
  description: 'Public waitlist: confirm the email of an earlier sign-up.'
  name: Vicem Waitlist API
  slug: vicem-ai-waitlist-api
- baseURL: https://api.vicem.ai
  baseurl_source: declared
  description: Provider-signed callbacks (Stripe, mail). Verified against the provider signature, not a bearer token.
  name: Vicem Webhooks API
  slug: vicem-ai-webhooks-api
artifact_total: 27
common:
- group: agent
  href: https://artifacts.apis.io/vicem-ai/agentic-access/vicem-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vicem-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vicem-ai/plans/vicem-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vicem-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vicem-ai/rules/vicem-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/vicem-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/vicem-ai/json-ld/vicem-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vicem-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/vicem-ai/vocabulary/vicem-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vicem-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vicem-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vicem-ai/data-model/vicem-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vicem-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vicem-ai/changelog/vicem-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vicem-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/vicem-ai/errors/vicem-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vicem-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vicem-ai/conformance/vicem-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vicem-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vicem-ai/llms/vicem-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vicem-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/vicem-ai/well-known/vicem-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vicem-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/vicem-ai/hosts/vicem-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vicem-ai-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://vicem.ai/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vicem.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://vicem.ai/help
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vicem.ai/
- group: auth
  title: ''
  type: Security
  url: https://vicem.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vicem.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://vicem.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://vicem.ai/press
- group: start
  title: ''
  type: Login
  url: https://app.vicem.ai/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://vicem.ai/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://vicem.ai/developers/mcp
- group: operate
  title: ''
  type: ChangeLog
  url: https://vicem.ai/changelog
- group: auth
  href: https://artifacts.apis.io/vicem-ai/authentication/vicem-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vicem-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vicem-ai/security/vicem-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vicem-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vicem.ai/
created: '2026-11-28'
description: Vicem provides an AI-powered personal receptionist service that answers business phone calls, transcribes conversations, books appointments into calendars, and forwards calls. It supports multiple languages, offers pricing plans, and integrates with Google listings and various business tools.
image: https://vicem.ai/og.png
json_schemas:
- name: AnswersResponse
  property_count: 9
  slug: vicem-ai-answers-response
- name: ErrandResponse
  property_count: 64
  slug: vicem-ai-errand-response
- name: ForwardingResponse
  property_count: 56
  slug: vicem-ai-forwarding-response
- name: SaveRuleResponse
  property_count: 4
  slug: vicem-ai-save-rule-response
- name: TodayResponse
  property_count: 45
  slug: vicem-ai-today-response
- name: ValueReportResponse
  property_count: 27
  slug: vicem-ai-value-report-response
jsonld:
- class_count: 120
  name: Vicem Ai Context
  property_count: 270
  slug: vicem-ai-context
layout: provider
modified: '2026-11-28'
name: Vicem
nav: Providers
network: true
overview: 'Vicem publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, Invites API, Onboarding API, and 9 more. Tagged areas include AI Receptionist, Call Answering, and Phone forwarding.


  The Vicem catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vicem''s developer surface includes changelog, support, pricing, documentation, authentication, and 23 more developer resources.'
plans:
- name: Vicem Plans Pricing
  plan_count: 2
  slug: vicem-ai-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Vicem API Rules
  rule_count: 57
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 7
  slug: vicem-ai-rules
score:
  band: strong
  composite: 60.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: 8.18
      facet: upsert
      mean: 7.06
      score: 88.9
      weight: 0.1
    base: 50.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.88
  coverage:
    artifact_dirs: 22
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 67.4
    developer_ergonomics: 36.6
    discoverability: 66.1
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.9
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
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 88.9
security:
- kind: authentication
  name: Vicem Authentication
  slug: vicem-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Vicem Domain Security
  slug: vicem-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: vicem-ai-join-and-listen
  slug: vicem-ai-join-and-listen
  url: https://artifacts.apis.io/vicem-ai/skills/vicem-ai-join-and-listen.md
- name: vicem-ai-onboarding-flow
  slug: vicem-ai-onboarding-flow
  url: https://artifacts.apis.io/vicem-ai/skills/vicem-ai-onboarding-flow.md
- name: vicem-ai-receipt-confirmation
  slug: vicem-ai-receipt-confirmation
  url: https://artifacts.apis.io/vicem-ai/skills/vicem-ai-receipt-confirmation.md
slug: vicem-ai
tags:
- AI Receptionist
- Call Answering
- Phone forwarding
website: https://vicem.ai/
---
