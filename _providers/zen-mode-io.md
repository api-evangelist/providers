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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: ZenMode Agentic Access
  operation_count: 25
  slug: zen-mode-io-agentic-access
  summary_line: 25 operations · 13 acting
api_count: 1
apis:
- description: Read and steer ZenMode LinkedIn outreach.
  name: ZenMode API
  slug: zenmode-api
- baseURL: https://www.zen-mode.io
  baseurl_source: declared
  description: Every action the desktop app took on LinkedIn, including skips and failures.
  name: ZenMode Activity API
  slug: zen-mode-io-activity-api
- baseURL: https://www.zen-mode.io
  baseurl_source: declared
  description: Funnel counts and daily series.
  name: ZenMode Analytics API
  slug: zen-mode-io-analytics-api
- baseURL: https://www.zen-mode.io
  baseurl_source: declared
  description: Every stored LinkedIn conversation, leads and non-leads, with how complete each is; and replies.
  name: ZenMode Conversations API
  slug: zen-mode-io-conversations-api
- baseURL: https://www.zen-mode.io
  baseurl_source: declared
  description: Contacts in your campaigns and their message history.
  name: ZenMode Leads API
  slug: zen-mode-io-leads-api
- baseURL: https://www.zen-mode.io
  baseurl_source: declared
  description: Whether the desktop app is running.
  name: ZenMode Status API
  slug: zen-mode-io-status-api
- baseURL: https://www.zen-mode.io
  baseurl_source: declared
  description: Account-wide exclusions.
  name: ZenMode Suppressions API
  slug: zen-mode-io-suppressions-api
- baseURL: https://www.zen-mode.io
  baseurl_source: declared
  description: Actions queued for the desktop app.
  name: ZenMode Tasks API
  slug: zen-mode-io-tasks-api
- baseURL: https://www.zen-mode.io
  baseurl_source: declared
  description: Outbound event delivery.
  name: ZenMode Webhooks API
  slug: zen-mode-io-webhooks-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/zen-mode-io/capabilities/zen-mode-io-capability-edges.yml
  title: ZenMode Business Capability Map
  type: CapabilityMap
  url: capabilities/zen-mode-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zen-mode-io/agentic-access/zen-mode-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zen-mode-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/zen-mode-io/plans/zen-mode-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zen-mode-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zen-mode-io/rules/zen-mode-io-rules.yml
  title: ''
  type: Spectral
  url: rules/zen-mode-io-rules.yml
- group: design
  href: https://artifacts.apis.io/zen-mode-io/json-ld/zen-mode-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zen-mode-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/zen-mode-io/vocabulary/zen-mode-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zen-mode-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zen-mode-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zen-mode-io/data-model/zen-mode-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zen-mode-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/zen-mode-io/errors/zen-mode-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zen-mode-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zen-mode-io/conformance/zen-mode-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zen-mode-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zen-mode-io/llms/zen-mode-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zen-mode-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/zen-mode-io/well-known/zen-mode-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zen-mode-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/zen-mode-io/hosts/zen-mode-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zen-mode-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/zen-mode-io/vendors/zen-mode-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zen-mode-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.zen-mode.io/status
- group: auth
  title: ''
  type: Security
  url: https://www.zen-mode.io/security
- group: operate
  title: ''
  type: Roadmap
  url: https://www.zen-mode.io/roadmap
- group: start
  title: ''
  type: Login
  url: https://www.zen-mode.io/sign-in
- group: docs
  title: ''
  type: APIReference
  url: https://www.zen-mode.io/guide/getting-started
- group: auth
  href: https://artifacts.apis.io/zen-mode-io/authentication/zen-mode-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zen-mode-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zen-mode-io/security/zen-mode-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zen-mode-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zen-mode.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zen-mode.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zen-mode.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zen-mode.io/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.zen-mode.io/blog
created: '2026-11-29'
description: ZenMode Ltd provides LinkedIn outreach automation tools that help sales teams and agencies generate meetings at scale. The platform automates connection requests, personalized messaging, follow‑ups, and AI‑generated content, while respecting LinkedIn limits. Users can run campaigns from a web dashboard or a desktop app, with options for static residential IPs, voice notes, and integration with Claude or ChatGPT. Plans start with a 7‑day free trial and include API access for developers.
image: https://www.zen-mode.io/opengraph-image?ebea523223f207da
jsonld:
- class_count: 7
  name: Zen Mode Io Context
  property_count: 44
  slug: zen-mode-io-context
layout: provider
modified: '2026-11-29'
name: ZenMode
nav: Providers
network: true
overview: 'ZenMode publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Activity API, Analytics API, Conversations API, and 6 more. Tagged areas include Automation, Sales, LinkedIn, Artificial Intelligence, and Software-as-a-Service.


  The ZenMode catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ZenMode''s developer surface includes API reference, authentication, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: ZenMode Plans Pricing
  plan_count: 7
  slug: zen-mode-io-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: ZenMode API Rules
  rule_count: 68
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 2
  slug: zen-mode-io-rules
score:
  band: developing
  composite: 48.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.12
  coverage:
    artifact_dirs: 24
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 60.8
    developer_ergonomics: 22.7
    discoverability: 73.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ZenMode Authentication
  slug: zen-mode-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ZenMode Domain Security
  slug: zen-mode-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: zen-mode-io-create-lead-with-messages
  slug: zen-mode-io-create-lead-with-messages
  url: https://artifacts.apis.io/zen-mode-io/skills/zen-mode-io-create-lead-with-messages.md
- name: zen-mode-io-reply-conversation
  slug: zen-mode-io-reply-conversation
  url: https://artifacts.apis.io/zen-mode-io/skills/zen-mode-io-reply-conversation.md
- name: zen-mode-io-suppression-management
  slug: zen-mode-io-suppression-management
  url: https://artifacts.apis.io/zen-mode-io/skills/zen-mode-io-suppression-management.md
slug: zen-mode-io
tags:
- Automation
- Sales
- LinkedIn
- Artificial Intelligence
- Software-as-a-Service
- Marketing
website: https://www.zen-mode.io/
---
