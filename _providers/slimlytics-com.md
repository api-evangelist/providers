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
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 47.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 6
  name: Slimlytics Agentic Access
  operation_count: 114
  slug: slimlytics-com-agentic-access
  summary_line: 114 operations · 62 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://slimlytics.com
  baseurl_source: declared
  description: Current account identity, signed-in devices, and passkeys.
  name: Slimlytics Account API
  slug: slimlytics-com-account-api
- baseURL: https://slimlytics.com
  baseurl_source: declared
  description: Platform administration. Requires an admin account and a session that verified a passkey within 12 hours; API tokens are refused.
  name: Slimlytics Admin API
  slug: slimlytics-com-admin-api
- baseURL: https://slimlytics.com
  baseurl_source: declared
  description: Expiring, revocable personal API tokens for CLI and agent access.
  name: Slimlytics API tokens API
  slug: slimlytics-com-api-tokens-api
- baseURL: https://slimlytics.com
  baseurl_source: declared
  description: Password and passkey sign-in, rotating refresh tokens, and passkey step-up (MFA).
  name: Slimlytics Authentication API
  slug: slimlytics-com-authentication-api
- baseURL: https://slimlytics.com
  baseurl_source: declared
  description: Hosted plans, Stripe Checkout and Customer Portal, and the Stripe webhook. Disabled unless BILLING_ENABLED=true.
  name: Slimlytics Billing API
  slug: slimlytics-com-billing-api
- baseURL: https://slimlytics.com
  baseurl_source: declared
  description: Privacy-preserving browser event ingestion.
  name: Slimlytics Collection API
  slug: slimlytics-com-collection-api
- baseURL: https://slimlytics.com
  baseurl_source: declared
  description: Event and path-pattern conversion goals.
  name: Slimlytics Goals API
  slug: slimlytics-com-goals-api
- baseURL: https://slimlytics.com
  baseurl_source: declared
  description: Browser login and public client registration for the MCP resource.
  name: Slimlytics MCP OAuth API
  slug: slimlytics-com-mcp-oauth-api
- baseURL: https://slimlytics.com
  baseurl_source: declared
  description: Short-lived-session-authenticated server-sent events.
  name: Slimlytics Real time API
  slug: slimlytics-com-real-time-api
- baseURL: https://slimlytics.com
  baseurl_source: declared
  description: Account-authorized analytics, visitors, events, and exports.
  name: Slimlytics Reporting API
  slug: slimlytics-com-reporting-api
- baseURL: https://slimlytics.com
  baseurl_source: declared
  description: Site lifecycle, canonical domains, collection keys, and settings.
  name: Slimlytics Sites API
  slug: slimlytics-com-sites-api
- baseURL: https://slimlytics.com
  baseurl_source: declared
  description: Health, readiness, and machine-readable documentation.
  name: Slimlytics System API
  slug: slimlytics-com-system-api
- baseURL: https://slimlytics.com
  baseurl_source: declared
  description: First-party JavaScript and reverse-proxy configuration.
  name: Slimlytics Tracking setup API
  slug: slimlytics-com-tracking-setup-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/slimlytics-com/capabilities/slimlytics-com-capability-edges.yml
  title: Slimlytics Business Capability Map
  type: CapabilityMap
  url: capabilities/slimlytics-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/slimlytics-com/agentic-access/slimlytics-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/slimlytics-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/slimlytics-com/plans/slimlytics-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slimlytics-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/slimlytics-com/rules/slimlytics-com-rules.yml
  title: ''
  type: Spectral
  url: rules/slimlytics-com-rules.yml
- group: design
  href: https://artifacts.apis.io/slimlytics-com/json-ld/slimlytics-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/slimlytics-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/slimlytics-com/vocabulary/slimlytics-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/slimlytics-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/slimlytics-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/slimlytics-com/data-model/slimlytics-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/slimlytics-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/slimlytics-com/cli/slimlytics-com-cli.yml
  title: ''
  type: CLI
  url: cli/slimlytics-com-cli.yml
- group: design
  href: https://artifacts.apis.io/slimlytics-com/conventions/slimlytics-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/slimlytics-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/slimlytics-com/conventions/slimlytics-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/slimlytics-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/slimlytics-com/authentication/slimlytics-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/slimlytics-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/slimlytics-com/errors/slimlytics-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/slimlytics-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/slimlytics-com/conformance/slimlytics-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/slimlytics-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/slimlytics-com/well-known/slimlytics-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slimlytics-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/slimlytics-com/hosts/slimlytics-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/slimlytics-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://slimlytics.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://slimlytics.com/docs/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://slimlytics.com/docs/api
- group: auth
  href: https://artifacts.apis.io/slimlytics-com/security/slimlytics-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slimlytics-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slimlytics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://slimlytics.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://slimlytics.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://slimlytics.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://slimlytics.com/terms
- group: company
  title: ''
  type: About
  url: https://slimlytics.com/about
created: '2026-11-24'
description: Slimlytics provides private, privacy‑first web analytics focused on real‑time visitor activity without invasive tracking. It offers self‑hosted open‑source deployment or hosted plans, cookieless data collection, and AI‑agent integration for automated insights. The service respects Do Not Track and Global Privacy Control, delivering dashboards, reports, and goal tracking while keeping visitor data private.
image: https://slimlytics.com/og-image.jpg
json_schemas:
- name: CollectInput
  property_count: 9
  slug: slimlytics-com-collect-input
- name: CollectionHealth
  property_count: 6
  slug: slimlytics-com-collection-health
- name: ConversionsReport
  property_count: 11
  slug: slimlytics-com-conversions-report
- name: Overview
  property_count: 9
  slug: slimlytics-com-overview
- name: Site
  property_count: 18
  slug: slimlytics-com-site
- name: SiteSummary
  property_count: 7
  slug: slimlytics-com-site-summary
jsonld:
- class_count: 38
  name: Slimlytics Com Context
  property_count: 118
  slug: slimlytics-com-context
layout: provider
modified: '2026-11-24'
name: Slimlytics
nav: Providers
network: true
overview: 'Slimlytics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Admin API, API tokens API, and 10 more. Tagged areas include Company, Analytics, Privacy, Real-Time, and Open Source.


  The Slimlytics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Slimlytics'' developer surface includes CLI, authentication, getting-started guide, API reference, documentation, pricing, and 20 more developer resources.'
plans:
- name: Slimlytics Plans Pricing
  plan_count: 4
  slug: slimlytics-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Slimlytics API Rules
  rule_count: 58
  severity_counts:
    error: 44
    hint: 0
    info: 5
    warn: 9
  slug: slimlytics-com-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 48.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.12
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 66.1
    developer_ergonomics: 50.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Slimlytics Authentication
  slug: slimlytics-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Slimlytics Domain Security
  slug: slimlytics-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 5
skills:
- name: slimlytics-com-collect-event
  slug: slimlytics-com-collect-event
  url: https://artifacts.apis.io/slimlytics-com/skills/slimlytics-com-collect-event.md
- name: slimlytics-com-create-and-get-site
  slug: slimlytics-com-create-and-get-site
  url: https://artifacts.apis.io/slimlytics-com/skills/slimlytics-com-create-and-get-site.md
- name: slimlytics-com-manage-passkeys
  slug: slimlytics-com-manage-passkeys
  url: https://artifacts.apis.io/slimlytics-com/skills/slimlytics-com-manage-passkeys.md
- name: slimlytics-com-reporting-overview
  slug: slimlytics-com-reporting-overview
  url: https://artifacts.apis.io/slimlytics-com/skills/slimlytics-com-reporting-overview.md
- name: slimlytics-com-subscribe-to-billing-plan
  slug: slimlytics-com-subscribe-to-billing-plan
  url: https://artifacts.apis.io/slimlytics-com/skills/slimlytics-com-subscribe-to-billing-plan.md
slug: slimlytics-com
tags:
- Company
- Analytics
- Privacy
- Real-Time
- Open Source
- AI Integration
website: https://slimlytics.com/
---
