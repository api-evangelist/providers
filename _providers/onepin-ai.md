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
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Onepin Agentic Access
  operation_count: 1
  slug: onepin-ai-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: REST API for Onepin voice platform
  name: Onepin API
  slug: onepin-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/onepin-ai/agentic-access/onepin-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/onepin-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/onepin-ai/plans/onepin-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onepin-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/onepin-ai/rules/onepin-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/onepin-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/onepin-ai/vocabulary/onepin-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/onepin-ai-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/onepin-ai/cli/onepin-ai-cli.yml
  title: ''
  type: CLI
  url: cli/onepin-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/onepin-ai/conventions/onepin-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/onepin-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/onepin-ai/conventions/onepin-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/onepin-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/onepin-ai/authentication/onepin-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onepin-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/onepin-ai/errors/onepin-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/onepin-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/onepin-ai/conformance/onepin-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onepin-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/onepin-ai/llms/onepin-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onepin-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/onepin-ai/mcp/onepin-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/onepin-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/onepin-ai/well-known/onepin-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onepin-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/onepin-ai/hosts/onepin-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onepin-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/onepin-ai/vendors/onepin-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onepin-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/onepin-ai/packages/onepin-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/onepin-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/onepin-ai/packages/onepin-ai-packages.yml
  title: ''
  type: Packages
  url: packages/onepin-ai-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.onepin.ai/sign-up
- group: company
  title: ''
  type: Blog
  url: https://onepin.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://onepin.ai/docs/get-started/quickstart
- group: auth
  href: https://artifacts.apis.io/onepin-ai/security/onepin-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onepin-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onepin.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://onepin.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://onepin.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onepin.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onepin.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://onepin.ai/faq
created: '2026-11-19'
description: Onepin provides an AI voice production platform that transforms scripts into high‑quality, natural‑sounding speech across multiple languages. The service validates, cleans, and optimizes text before synthesis, offering over 50 TTS models, multilingual support, and tools for developers to integrate voice capabilities via REST APIs, SDKs, and a command‑line interface.
image: https://onepin.ai/onepin-og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at onepin.ai.
  name: Onepin MCP Server
  slug: onepin-ai-mcp-yml
modified: '2026-11-19'
name: Onepin
nav: Providers
network: true
overview: 'Onepin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Text-to-Speech, AI Voice, and Speech Production.


  The Onepin catalog on APIs.io includes 1 Spectral governance ruleset.


  Onepin''s developer surface includes CLI, authentication, signup flow, engineering blog, getting-started guide, documentation, pricing, and 20 more developer resources.'
plans:
- name: Onepin Plans Pricing
  plan_count: 5
  slug: onepin-ai-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Onepin API Rules
  rule_count: 24
  severity_counts:
    error: 22
    hint: 0
    info: 1
    warn: 1
  slug: onepin-ai-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 17.9
      score: 20.9
      weight: 0.15
    base: 33.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.26
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.3
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Onepin Authentication
  slug: onepin-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Onepin Domain Security
  slug: onepin-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onepin-ai
tags:
- Text-to-Speech
- AI Voice
- Speech Production
website: https://onepin.ai/
---
