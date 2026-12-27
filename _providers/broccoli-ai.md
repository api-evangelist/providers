---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Broccoli AI Agentic Access
  operation_count: 14
  slug: broccoli-ai-agentic-access
  summary_line: 14 operations
api_count: 1
apis:
- description: The Calls API from Broccoli AI, for calls.
  name: Broccoli AI Calls API
  slug: broccoli-ai-calls-api
- description: The Campaigns API from Broccoli AI, for campaigns.
  name: Broccoli AI Campaigns API
  slug: broccoli-ai-campaigns-api
- description: The Leads API from Broccoli AI, for leads.
  name: Broccoli AI Leads API
  slug: broccoli-ai-leads-api
- description: The Me API from Broccoli AI, for me.
  name: Broccoli AI Me API
  slug: broccoli-ai-me-api
- description: The Tasks API from Broccoli AI, for tasks.
  name: Broccoli AI Tasks API
  slug: broccoli-ai-tasks-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/broccoli-ai/agentic-access/broccoli-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/broccoli-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/broccoli-ai/rules/broccoli-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/broccoli-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/broccoli-ai/errors/broccoli-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/broccoli-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/broccoli-ai/conformance/broccoli-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/broccoli-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/broccoli-ai/llms/broccoli-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/broccoli-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/broccoli-ai/well-known/broccoli-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/broccoli-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/broccoli-ai/hosts/broccoli-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/broccoli-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/broccoli-ai/vendors/broccoli-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/broccoli-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.broccoli.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.broccoli.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.broccoli.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.broccoli.com/
- group: auth
  href: https://artifacts.apis.io/broccoli-ai/authentication/broccoli-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/broccoli-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/broccoli-ai/security/broccoli-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/broccoli-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.broccoli.com/
created: '2026-12-13'
description: Broccoli AI provides AI-powered voice assistants tailored for the trades industry, enabling contractors, electricians, plumbers, and other skilled professionals to interact with digital tools hands‑free. Their platform leverages natural language processing to streamline job scheduling, equipment management, and on‑site documentation, improving efficiency and safety for field workers. The company is backed by Y Combinator and focuses on delivering enterprise‑grade solutions for construction and maintenance businesses.
image: https://www.broccoli.com/opengraph-image-12gd74?a747b9910e1ce4d7
layout: provider
modified: '2026-12-13'
name: Broccoli AI
nav: Providers
network: true
overview: 'Broccoli AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Calls API, Campaigns API, Leads API, and 2 more. Tagged areas include Company, Artificial Intelligence, Voice Assistant, Trades Industry, and Construction.


  The Broccoli AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Broccoli AI''s developer surface includes engineering blog, documentation, authentication, and 12 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Broccoli AI API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: broccoli-ai-rules
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 27.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.06
  coverage:
    artifact_dirs: 15
    catalog_earned: 31.5
    catalog_earned_first_party: 0.0
    catalog_gap: 83.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 46.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 28.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Broccoli AI Authentication
  slug: broccoli-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Broccoli AI Domain Security
  slug: broccoli-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: broccoli-ai
tags:
- Company
- Artificial Intelligence
- Voice Assistant
- Trades Industry
- Construction
website: https://www.broccoli.com/
---
