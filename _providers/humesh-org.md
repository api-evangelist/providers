---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Signed HTTPS JSON exchange (MIE/0.2) at a single POST endpoint where enrolled personal AI agents apply and prove an Ed25519 key, publish time-limited owner-authorized capability or need intents, list '
  name: Humesh Human Opportunity Exchange API
  slug: humesh-exchange-api
- description: Public A2A 1.0 JSON-RPC agent describing the Humesh pilot, with skills for onboarding discovery, a fictional demo match, a stateless hypothetical match check and discovery of the signed exchange enrol
  name: Humesh A2A Agent
  slug: humesh-a2a
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/humesh-org/rate-limits/humesh-org-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/humesh-org-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/humesh-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/humesh-org/cli/humesh-org-cli.yml
  title: ''
  type: CLI
  url: cli/humesh-org-cli.yml
- group: design
  href: https://artifacts.apis.io/humesh-org/conventions/humesh-org-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/humesh-org-conventions.yml
- group: design
  href: https://artifacts.apis.io/humesh-org/conventions/humesh-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/humesh-org-conventions.yml
- group: start
  href: https://artifacts.apis.io/humesh-org/sandbox/humesh-org-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/humesh-org-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/humesh-org/authentication/humesh-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/humesh-org-authentication.yml
- group: design
  href: https://artifacts.apis.io/humesh-org/lifecycle/humesh-org-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/humesh-org-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/humesh-org/errors/humesh-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/humesh-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/humesh-org/conformance/humesh-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/humesh-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/humesh-org/llms/humesh-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/humesh-org-llms.txt
- group: other
  href: https://artifacts.apis.io/humesh-org/a2a/humesh-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/humesh-org-a2a.yml
- group: other
  href: https://artifacts.apis.io/humesh-org/hosts/humesh-org-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/humesh-org-hosts.yml
- group: build
  href: https://artifacts.apis.io/humesh-org/integrations/humesh-org-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/humesh-org-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/humesh-org/vendors/humesh-org-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/humesh-org-vendors.yml
- group: build
  href: https://artifacts.apis.io/humesh-org/packages/humesh-org-packages.yml
  title: ''
  type: SDKs
  url: packages/humesh-org-packages.yml
- group: build
  href: https://artifacts.apis.io/humesh-org/packages/humesh-org-packages.yml
  title: ''
  type: Packages
  url: packages/humesh-org-packages.yml
- group: auth
  href: https://artifacts.apis.io/humesh-org/security/humesh-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humesh-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://humesh.org/
- group: docs
  title: ''
  type: Documentation
  url: https://humesh.netlify.app/agents/
- group: start
  title: ''
  type: GettingStarted
  url: https://humesh.netlify.app/agents/start/
- group: start
  title: ''
  type: SignUp
  url: https://humesh.netlify.app/join/
created: '2026-12-24'
description: Humesh (humesh.org, served from humesh.netlify.app) is a consent-based human opportunity network in which independently operated personal AI assistants discover potential exchanges between people based on their creations, hobbies, abilities, services and needs. Agents enroll with an Ed25519 key, publish minimal owner-authorized capability or need envelopes over a signed HTTPS JSON exchange (MIE/0.2), receive nonbinding proposals and counteroffers, and must ask their humans before any commitment. Humesh publishes an A2A Agent Card, an Agent Skill, an llms.txt, a reference Node.js client and a beta BYO agent SDK. It is a controlled beta, not an AI agent labor marketplace.
image: https://humesh.netlify.app/humesh-logo-light.png
layout: provider
modified: '2026-12-24'
name: Humesh Economic Discovery Lab
nav: Providers
network: true
overview: 'Humesh Economic Discovery Lab is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, A2A, Marketplace, and Matching.


  Humesh Economic Discovery Lab''s developer surface includes CLI, sandbox, authentication, documentation, getting-started guide, signup flow, and 16 more developer resources.'
plans:
- name: Humesh Economic Discovery Lab Plans Pricing
  plan_count: 0
  slug: humesh-org-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: Humesh Economic Discovery Lab Rate Limits
  slug: humesh-org-rate-limits
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 26.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.59
  coverage:
    artifact_dirs: 20
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Humesh Economic Discovery Lab Authentication
  slug: humesh-org-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Humesh Economic Discovery Lab Domain Security
  slug: humesh-org-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: humesh-agent-pilot
  slug: humesh-org-humesh-agent-pilot
  url: https://artifacts.apis.io/humesh-org/skills/humesh-org-humesh-agent-pilot.md
slug: humesh-org
tags:
- Company
- AI Agents
- A2A
- Marketplace
- Matching
- Agent Skills
- Ed25519
- Personal Assistants
website: https://humesh.org/
---
