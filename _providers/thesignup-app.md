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
    agent_skills: false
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
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 0
  name: The Sign Up App Agentic Access
  operation_count: 65
  slug: thesignup-app-agentic-access
  summary_line: 65 operations · 47 acting
api_count: 1
apis:
- baseURL: https://thesignup.app/api/v1
  baseurl_source: declared
  description: The Account API from The Sign Up App — 2 operation(s) for account.
  name: The Sign Up App Account API
  slug: thesignup-app-account-api
- baseURL: https://thesignup.app/api/v1
  baseurl_source: declared
  description: The AI API from The Sign Up App — 1 operation(s) for ai.
  name: The Sign Up App AI API
  slug: thesignup-app-ai-api
- baseURL: https://thesignup.app/api/v1
  baseurl_source: declared
  description: The Audit log API from The Sign Up App — 1 operation(s) for audit log.
  name: The Sign Up App Audit log API
  slug: thesignup-app-audit-log-api
- baseURL: https://thesignup.app/api/v1
  baseurl_source: declared
  description: The Connected agents API from The Sign Up App — 1 operation(s) for connected agents.
  name: The Sign Up App Connected agents API
  slug: thesignup-app-connected-agents-api
- baseURL: https://thesignup.app/api/v1
  baseurl_source: declared
  description: The Days API from The Sign Up App — 5 operation(s) for days.
  name: The Sign Up App Days API
  slug: thesignup-app-days-api
- baseURL: https://thesignup.app/api/v1
  baseurl_source: declared
  description: The Items API from The Sign Up App — 2 operation(s) for items.
  name: The Sign Up App Items API
  slug: thesignup-app-items-api
- baseURL: https://thesignup.app/api/v1
  baseurl_source: declared
  description: The Participants API from The Sign Up App — 7 operation(s) for participants.
  name: The Sign Up App Participants API
  slug: thesignup-app-participants-api
- baseURL: https://thesignup.app/api/v1
  baseurl_source: declared
  description: The Signups API from The Sign Up App — 10 operation(s) for signups.
  name: The Sign Up App Signups API
  slug: thesignup-app-signups-api
- baseURL: https://thesignup.app/api/v1
  baseurl_source: declared
  description: The Slots API from The Sign Up App — 14 operation(s) for slots.
  name: The Sign Up App Slots API
  slug: thesignup-app-slots-api
- baseURL: https://thesignup.app/api/v1
  baseurl_source: declared
  description: The Webhooks API from The Sign Up App — 9 operation(s) for webhooks.
  name: The Sign Up App Webhooks API
  slug: thesignup-app-webhooks-api
artifact_total: 23
asyncapis:
- description: ''
  name: Thesignup App Webhooks
  slug: thesignup-app-webhooks
common:
- group: other
  href: https://artifacts.apis.io/thesignup-app/capabilities/thesignup-app-capability-edges.yml
  title: The Sign Up App Business Capability Map
  type: CapabilityMap
  url: capabilities/thesignup-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/thesignup-app/agentic-access/thesignup-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thesignup-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/thesignup-app/plans/thesignup-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thesignup-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/thesignup-app/rules/thesignup-app-rules.yml
  title: ''
  type: Spectral
  url: rules/thesignup-app-rules.yml
- group: design
  href: https://artifacts.apis.io/thesignup-app/json-ld/thesignup-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thesignup-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/thesignup-app/vocabulary/thesignup-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thesignup-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/thesignup-app/asyncapi/thesignup-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/thesignup-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/thesignup-app/data-model/thesignup-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thesignup-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/thesignup-app/cli/thesignup-app-cli.yml
  title: ''
  type: CLI
  url: cli/thesignup-app-cli.yml
- group: design
  href: https://artifacts.apis.io/thesignup-app/conventions/thesignup-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/thesignup-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/thesignup-app/conventions/thesignup-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thesignup-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/thesignup-app/authentication/thesignup-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thesignup-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/thesignup-app/errors/thesignup-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thesignup-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thesignup-app/conformance/thesignup-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thesignup-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thesignup-app/llms/thesignup-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thesignup-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/thesignup-app/well-known/thesignup-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thesignup-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/thesignup-app/hosts/thesignup-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thesignup-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/thesignup-app/vendors/thesignup-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thesignup-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/thesignup-app/packages/thesignup-app-packages.yml
  title: ''
  type: SDKs
  url: packages/thesignup-app-packages.yml
- group: build
  href: https://artifacts.apis.io/thesignup-app/packages/thesignup-app-packages.yml
  title: ''
  type: Packages
  url: packages/thesignup-app-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thesignup
- group: auth
  href: https://artifacts.apis.io/thesignup-app/security/thesignup-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thesignup-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thesignup.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.thesignup.app/
- group: docs
  title: ''
  type: APIReference
  url: https://thesignup.app/v1/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.thesignup.app/docs/mcp/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://thesignup.app/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thesignup.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thesignup.app/terms
- group: start
  title: ''
  type: SignUp
  url: https://thesignup.app/compare/signupgenius-alternatives
created: '2026-11-26'
description: The Sign Up App provides a simple, link‑based event signup platform aimed at schools, parent‑teacher groups, coaches and volunteers. Users create a shareable signup link without needing an account or app. The service handles sign‑ups, sends reminders, allows cancellations, and supports recurring events. It emphasizes ease of use, no‑credit‑card start, and privacy‑focused data handling, targeting community organizers and small groups.
image: https://thesignup.app/opengraph-image?96d6547ba8d77b51
json_schemas:
- name: CancelDayResponse
  property_count: 0
  slug: thesignup-app-cancel-day-response
- name: CreateItemRequest
  property_count: 9
  slug: thesignup-app-create-item-request
- name: CreateSlotSeriesRequest
  property_count: 6
  slug: thesignup-app-create-slot-series-request
- name: TimeSlot
  property_count: 15
  slug: thesignup-app-time-slot
- name: UpdateRegistrationRequest
  property_count: 6
  slug: thesignup-app-update-registration-request
- name: UpdateSignupRequest
  property_count: 10
  slug: thesignup-app-update-signup-request
jsonld:
- class_count: 101
  name: Thesignup App Context
  property_count: 206
  slug: thesignup-app-context
layout: provider
modified: '2026-11-26'
name: The Sign Up App
nav: Providers
network: true
overview: 'The Sign Up App publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, AI API, Audit log API, and 7 more. Tagged areas include Event Signup, Community, Free Tier, and Education.


  The The Sign Up App catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  The Sign Up App''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 23 more developer resources.'
plans:
- name: The Sign Up App Plans Pricing
  plan_count: 3
  slug: thesignup-app-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: The Sign Up App API Rules
  rule_count: 52
  severity_counts:
    error: 39
    hint: 0
    info: 4
    warn: 9
  slug: thesignup-app-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 18.4
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 53.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.3
  coverage:
    artifact_dirs: 26
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.5
    developer_ergonomics: 55.8
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 57.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: The Sign Up App Authentication
  slug: thesignup-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: The Sign Up App Domain Security
  slug: thesignup-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thesignup-app
tags:
- Event Signup
- Community
- Free Tier
- Education
website: https://thesignup.app/
---
