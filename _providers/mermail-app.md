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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: half
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    pagination_ratio: false
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Mermail Agentic Access
  operation_count: 16
  slug: mermail-app-agentic-access
  summary_line: 16 operations · 5 acting
api_count: 1
apis:
- baseURL: https://console.mermail.app
  baseurl_source: declared
  description: The Agent API from Mermail — 13 operation(s) for agent.
  name: Mermail Agent API
  slug: mermail-app-agent-api
- baseURL: https://console.mermail.app
  baseurl_source: declared
  description: The Mermail Agent Marketplace API from Mermail — 1 operation(s) for mermail agent marketplace.
  name: Mermail Mermail Agent Marketplace API
  slug: mermail-app-mermail-agent-marketplace-api
artifact_total: 9
asyncapis:
- description: ''
  name: Mermail App Webhooks
  slug: mermail-app-webhooks
common:
- group: other
  href: https://artifacts.apis.io/mermail-app/capabilities/mermail-app-capability-edges.yml
  title: Mermail Business Capability Map
  type: CapabilityMap
  url: capabilities/mermail-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mermail-app/agentic-access/mermail-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mermail-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mermail-app/plans/mermail-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mermail-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mermail-app/rules/mermail-app-rules.yml
  title: ''
  type: Spectral
  url: rules/mermail-app-rules.yml
- group: agent
  href: https://artifacts.apis.io/mermail-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mermail-app/asyncapi/mermail-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mermail-app-webhooks.yml
- group: build
  href: https://artifacts.apis.io/mermail-app/cli/mermail-app-cli.yml
  title: ''
  type: CLI
  url: cli/mermail-app-cli.yml
- group: design
  href: https://artifacts.apis.io/mermail-app/conventions/mermail-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mermail-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/mermail-app/conventions/mermail-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mermail-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mermail-app/authentication/mermail-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mermail-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/mermail-app/errors/mermail-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mermail-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mermail-app/conformance/mermail-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mermail-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mermail-app/llms/mermail-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mermail-app-llms.txt
- group: other
  href: https://artifacts.apis.io/mermail-app/a2a/mermail-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mermail-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/mermail-app/well-known/mermail-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mermail-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/mermail-app/hosts/mermail-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mermail-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/mermail-app/vendors/mermail-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mermail-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/mermail-app/packages/mermail-app-packages.yml
  title: ''
  type: SDKs
  url: packages/mermail-app-packages.yml
- group: build
  href: https://artifacts.apis.io/mermail-app/packages/mermail-app-packages.yml
  title: ''
  type: Packages
  url: packages/mermail-app-packages.yml
- group: auth
  href: https://artifacts.apis.io/mermail-app/security/mermail-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mermail-app-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mermail.app
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mermail.app/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mermail.app/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.mermail.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://mermail.app/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.mermail.app/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.mermail.app/legal/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://mermail.app/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mermail.app/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.mermail.app/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.mermail.app/.well-known/skills/index.json
created: '2026-11-18'
description: Mermail provides email and wallet infrastructure for AI agents, offering dedicated inboxes, API and MCP integration, and optional Agent Wallet for controlled payments. It enables auto GTM, customer support automation, and custom domain support, targeting businesses and developers seeking AI-driven communication and transaction capabilities.
image: https://mermail.app/opengraph-image?e752027ecaabee9c
layout: provider
modified: '2026-11-18'
name: Mermail
nav: Providers
network: true
overview: 'Mermail publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Agent API and Mermail Agent Marketplace API. Tagged areas include Email, Artificial Intelligence, Wallets, and Automation.


  The Mermail catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Mermail''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 24 more developer resources.'
plans:
- name: Mermail Plans Pricing
  plan_count: 4
  slug: mermail-app-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Mermail API Rules
  rule_count: 49
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 2
  slug: mermail-app-rules
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 19.5
      score: 18.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.74
  coverage:
    artifact_dirs: 26
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 56.4
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mermail-app/mermail-app-2026-12-08T231024.png
security:
- kind: authentication
  name: Mermail Authentication
  slug: mermail-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Mermail Domain Security
  slug: mermail-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: mermail-app-send-email
  slug: mermail-app-send-email
  url: https://artifacts.apis.io/mermail-app/skills/mermail-app-send-email.md
slug: mermail-app
tags:
- Email
- Artificial Intelligence
- Wallets
- Automation
website: https://mermail.app/
---
