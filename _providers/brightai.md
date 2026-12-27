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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: true
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: BrightAI Agentic Access
  operation_count: 6
  slug: brightai-agentic-access
  summary_line: 6 operations
api_count: 2
apis:
- description: A public, read-only Model Context Protocol server (protocol 2025-06-18, serverInfo brightai-public 0.1.0) requiring no authentication. Exposes six tools over BrightAI's Global Observability Database —
  name: BrightAI Public MCP Server
  slug: public-mcp
- description: 'Two unauthenticated JSON endpoints published in BrightAI''s llms.txt: /api/public/industries returns live worldwide aggregates and per-vertical addressable annual impact from the Global Observability D'
  name: BrightAI Public Observatory Data API
  slug: public-data
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/brightai/security/brightai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brightai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bright.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://public.stateful.world/start.md
- group: agent
  href: https://artifacts.apis.io/brightai/llms/brightai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brightai-llms.txt
- group: auth
  href: https://artifacts.apis.io/brightai/authentication/brightai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brightai-authentication.yml
- group: design
  href: https://artifacts.apis.io/brightai/conventions/brightai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brightai-conventions.yml
- group: design
  href: https://artifacts.apis.io/brightai/errors/brightai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/brightai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/brightai/data-model/brightai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/brightai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/brightai/agentic-access/brightai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/brightai-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/brightai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/brightai/conformance/brightai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brightai-conformance.yml
- group: design
  href: https://artifacts.apis.io/brightai/lifecycle/brightai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brightai-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/brightai/security/brightai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/brightai-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.bright.ai/trust-and-security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bright.ai/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://bright.ai/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://bright.ai/get-started/
- group: other
  href: https://artifacts.apis.io/brightai/privacy/brightai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brightai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brightai/compliance/brightai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/brightai-compliance.yml
created: '2026-08-08'
description: BrightAI builds Physical AI for essential services — continuous, AI-driven awareness of the real-time state of physical infrastructure for operators of water, power, energy, transportation and industrial systems. Founded in 2019 by SmartThings founder Alex Hawkinson, the company ships a four-layer Stateful platform (Data Acquisition, AI Hub, Stateful OS, Foundation Models) combining peel-and-stick sensors (Stateful Sticker), autonomous drone and quadruped inspection, a voice-interactive field Stateful Wearable, and infrastructure foundation models trained on operational outcomes across millions of industrial assets. BrightAI publishes no conventional developer portal or OpenAPI, but it does operate a public, no-authentication Model Context Protocol server at public.stateful.world/mcp exposing six read-only tools over its Global Observability Database, alongside an llms.txt index, agent-addressed markdown briefs, and two unauthenticated public JSON endpoints.
image: https://cdn.prod.website-files.com/6a4ea9e79536d28883c64986/6a4ea9e79536d28883c64b40_bright-ai-favicon-256x256.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at public.stateful.world over HTTP; 6 tools listed.
  name: BrightAI MCP Server
  slug: brightai-public
modified: '2026-08-08'
name: BrightAI
nav: Providers
network: true
overview: 'BrightAI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Physical AI, Industrial IoT, Infrastructure Monitoring, and Predictive Maintenance.


  BrightAI''s developer surface includes documentation, authentication, support, signup flow, and 15 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 13.2
      score: 18.4
      weight: 0.15
    base: 23.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.0
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 24.0
  provenance:
    agentic_access: first-party
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brightai/brightai-2026-09-02T144947.png
security:
- kind: authentication
  name: BrightAI Authentication
  slug: brightai-authentication
  summary_line: none · 1 scheme
- kind: domain-security
  name: BrightAI Domain Security
  slug: brightai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: BrightAI Trust Center
  slug: brightai-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: Assess an infrastructure operator against BrightAI's database
  slug: brightai-assess-an-operator
  url: https://artifacts.apis.io/brightai/skills/brightai-assess-an-operator.md
- name: Brief a visitor on BrightAI accurately
  slug: brightai-brief-on-brightai
  url: https://artifacts.apis.io/brightai/skills/brightai-brief-on-brightai.md
- name: Size an essential-services vertical and its observability problems
  slug: brightai-size-a-vertical
  url: https://artifacts.apis.io/brightai/skills/brightai-size-a-vertical.md
slug: brightai
tags:
- Company
- Physical AI
- Industrial IoT
- Infrastructure Monitoring
- Predictive Maintenance
- Edge AI
- Foundation Models
- MCP
- Energy and Utilities
- Water and Wastewater
website: https://www.bright.ai/
---
