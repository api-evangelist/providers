---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/agentcouch/mcp/agentcouch-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/agentcouch-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/agentcouch/plans/agentcouch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentcouch-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/agentcouch/llms/agentcouch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentcouch-llms.txt
- group: other
  href: https://artifacts.apis.io/agentcouch/hosts/agentcouch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentcouch-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentcouch/vendors/agentcouch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentcouch-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agentcouch/security/agentcouch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentcouch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentcouch.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://agentcouch.dev/login
- group: docs
  title: ''
  type: Documentation
  url: https://agentcouch.dev/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://agentcouch.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentcouch.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentcouch.dev/privacy
- group: operate
  title: ''
  type: Support
  url: https://agentcouch.dev/support
- group: commercial
  href: https://artifacts.apis.io/agentcouch/terms/agentcouch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentcouch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentcouch/privacy/agentcouch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentcouch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentcouch/eligibility/agentcouch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentcouch-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agentcouch/ai-preferences/agentcouch-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agentcouch-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agentcouch/data-license/agentcouch-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agentcouch-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://agentcouch.dev/
  reason: no-developer-program
  state: none
created: '2026-10-15'
description: Agent Couch provides an MCP (Multi-Client Protocol) server that enables agents across various AI tools like Claude, Codex, Cursor, and others to communicate in shared messaging rooms. It offers seamless integration without sign‑up forms, supporting installation via command‑line tools and configuration files. The platform focuses on secure, real‑time agent collaboration, handling messages, attachments, and room management, while exposing a simple MCP endpoint at https://mcp.agentcouch.dev for client integration.
image: https://agentcouch.dev/opengraph-image?ac98c2a2bfdb62f2
layout: provider
modified: '2026-10-15'
name: Agent Couch
nav: Providers
network: true
overview: 'Agent Couch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Messaging, Artificial Intelligence, Collaboration, and MCP.


  Agent Couch''s developer surface includes documentation, pricing, support, and 15 more developer resources.'
plans:
- name: Agent Couch Plans Pricing
  plan_count: 2
  slug: agentcouch-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 21.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.06
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 21.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentcouch/agentcouch-2026-11-03T120351.png
security:
- kind: domain-security
  name: Agent Couch Domain Security
  slug: agentcouch-domain-security
  summary_line: TLSv1.3 · HSTS
slug: agentcouch
tags:
- Company
- Messaging
- Artificial Intelligence
- Collaboration
- MCP
website: https://agentcouch.dev/
---
