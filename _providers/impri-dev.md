---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
  score: 29.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 1
  name: Impri Agentic Access
  operation_count: 34
  slug: impri-dev-agentic-access
  summary_line: 34 operations · 22 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.impri.dev/v1
  baseurl_source: declared
  description: The Actions API from Impri — 4 operation(s) for actions.
  name: Impri Actions API
  slug: impri-dev-actions-api
- baseURL: https://api.impri.dev/v1
  baseurl_source: declared
  description: The Billing API from Impri — 4 operation(s) for billing.
  name: Impri Billing API
  slug: impri-dev-billing-api
- baseURL: https://api.impri.dev/v1
  baseurl_source: declared
  description: The Keys API from Impri — 2 operation(s) for keys.
  name: Impri Keys API
  slug: impri-dev-keys-api
- baseURL: https://api.impri.dev/v1
  baseurl_source: declared
  description: The Notification Channels API from Impri — 5 operation(s) for notification channels.
  name: Impri Notification Channels API
  slug: impri-dev-notification-channels-api
- baseURL: https://api.impri.dev/v1
  baseurl_source: declared
  description: The Project API from Impri — 4 operation(s) for project.
  name: Impri Project API
  slug: impri-dev-project-api
- baseURL: https://api.impri.dev/v1
  baseurl_source: declared
  description: The Push API from Impri — 2 operation(s) for push.
  name: Impri Push API
  slug: impri-dev-push-api
- baseURL: https://api.impri.dev/v1
  baseurl_source: declared
  description: The Watchers API from Impri — 2 operation(s) for watchers.
  name: Impri Watchers API
  slug: impri-dev-watchers-api
artifact_total: 20
asyncapis:
- description: ''
  name: Impri Dev Webhooks
  slug: impri-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/impri-dev/capabilities/impri-dev-capability-edges.yml
  title: Impri Business Capability Map
  type: CapabilityMap
  url: capabilities/impri-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/impri-dev/agentic-access/impri-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/impri-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/impri-dev/plans/impri-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/impri-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/impri-dev/rules/impri-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/impri-dev-rules.yml
- group: agent
  href: https://artifacts.apis.io/impri-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/impri-dev/asyncapi/impri-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/impri-dev-webhooks.yml
- group: build
  href: https://artifacts.apis.io/impri-dev/cli/impri-dev-cli.yml
  title: ''
  type: CLI
  url: cli/impri-dev-cli.yml
- group: auth
  href: https://artifacts.apis.io/impri-dev/authentication/impri-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/impri-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/impri-dev/errors/impri-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/impri-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/impri-dev/conformance/impri-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/impri-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/impri-dev/llms/impri-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/impri-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/impri-dev/well-known/impri-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/impri-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/impri-dev/hosts/impri-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/impri-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/impri-dev/vendors/impri-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/impri-dev-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://impri.dev/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://impri.dev/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://impri.dev/llms.txt
- group: auth
  href: https://artifacts.apis.io/impri-dev/security/impri-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/impri-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://impri.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://impri.dev/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://impri.dev/docs/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://impri.dev/docs/privacy
created: '2026-11-12'
description: Impri provides a human‑in‑the‑loop approval inbox for AI agents, letting developers gate actions such as refunds, emails, deployments, or database changes behind a human decision. The service offers a hosted cloud version with a free tier and an open‑source self‑hosted option, detailed documentation, SDKs, and webhook integrations to ensure safe, auditable AI operations.
image: https://impri.dev/assets/og/og-default.png
json_schemas:
- name: CreateActionBody
  property_count: 0
  slug: impri-dev-create-action-body
- name: CreateChannelBody
  property_count: 0
  slug: impri-dev-create-channel-body
- name: CreateWatcherBody
  property_count: 0
  slug: impri-dev-create-watcher-body
- name: DecisionBody
  property_count: 0
  slug: impri-dev-decision-body
- name: UpdateChannelBody
  property_count: 0
  slug: impri-dev-update-channel-body
- name: UpdateWatcherBody
  property_count: 0
  slug: impri-dev-update-watcher-body
layout: provider
modified: '2026-11-12'
name: Impri
nav: Providers
network: true
overview: 'Impri publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Actions API, Billing API, Keys API, and 4 more. Tagged areas include Artificial Intelligence, Human-in-the-loop, Approval, Automation, and Software-as-a-Service.


  The Impri catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Impri''s developer surface includes CLI, authentication, pricing, getting-started guide, API reference, documentation, and 16 more developer resources.'
plans:
- name: Impri Plans Pricing
  plan_count: 3
  slug: impri-dev-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Impri API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: impri-dev-rules
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.75
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.5
    catalog_earned_first_party: 12.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 61.6
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 47.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/impri-dev/impri-dev-2026-12-08T220223.png
security:
- kind: authentication
  name: Impri Authentication
  slug: impri-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Impri Domain Security
  slug: impri-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: impri-dev-approve-action
  slug: impri-dev-approve-action
  url: https://artifacts.apis.io/impri-dev/skills/impri-dev-approve-action.md
slug: impri-dev
tags:
- Artificial Intelligence
- Human-in-the-loop
- Approval
- Automation
- Software-as-a-Service
website: https://impri.dev/
---
