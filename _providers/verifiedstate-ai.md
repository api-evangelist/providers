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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: VerifiedState Agentic Access
  operation_count: 7
  slug: verifiedstate-ai-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.verifiedstate.ai
  baseurl_source: declared
  description: Ingest, query, and extract verified memory
  name: VerifiedState Memory API
  slug: verifiedstate-ai-memory-api
- baseURL: https://api.verifiedstate.ai
  baseurl_source: declared
  description: Health checks and namespace statistics
  name: VerifiedState Observability API
  slug: verifiedstate-ai-observability-api
- baseURL: https://api.verifiedstate.ai
  baseurl_source: declared
  description: Verify assertions and retrieve cryptographic receipts
  name: VerifiedState Verification API
  slug: verifiedstate-ai-verification-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/verifiedstate-ai/capabilities/verifiedstate-ai-capability-edges.yml
  title: VerifiedState Business Capability Map
  type: CapabilityMap
  url: capabilities/verifiedstate-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/verifiedstate-ai/agentic-access/verifiedstate-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/verifiedstate-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/verifiedstate-ai/plans/verifiedstate-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/verifiedstate-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/verifiedstate-ai/rules/verifiedstate-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/verifiedstate-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/verifiedstate-ai/vocabulary/verifiedstate-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/verifiedstate-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/verifiedstate-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/verifiedstate-ai/changelog/verifiedstate-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/verifiedstate-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/verifiedstate-ai/authentication/verifiedstate-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/verifiedstate-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/verifiedstate-ai/errors/verifiedstate-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/verifiedstate-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/verifiedstate-ai/conformance/verifiedstate-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verifiedstate-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/verifiedstate-ai/llms/verifiedstate-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verifiedstate-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/verifiedstate-ai/hosts/verifiedstate-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/verifiedstate-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/verifiedstate-ai/vendors/verifiedstate-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/verifiedstate-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://verifiedstate.ai/dashboard/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/verifiedstate
- group: operate
  title: ''
  type: ChangeLog
  url: https://verifiedstate.ai/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://verifiedstate.ai/docs/claude-code
- group: auth
  href: https://artifacts.apis.io/verifiedstate-ai/security/verifiedstate-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verifiedstate-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verifiedstate.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://verifiedstate.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.verifiedstate.ai/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://verifiedstate.ai/pricing
- group: auth
  title: ''
  type: Security
  url: https://verifiedstate.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://verifiedstate.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://verifiedstate.ai/legal
- group: operate
  title: ''
  type: Support
  url: https://verifiedstate.ai/contact
created: '2026-11-27'
description: VerifiedState provides a platform for capturing, verifying, and managing AI agent state and decisions. It offers an MCP server, API endpoints for ingesting, extracting, verifying, and querying data, as well as tools for compression, governance, and export. The service includes a dashboard for real‑time monitoring, pricing plans, security features, and extensive documentation for developers to integrate trusted state into their applications.
image: https://verifiedstate.ai/og-image.png
layout: provider
modified: '2026-11-27'
name: VerifiedState
nav: Providers
network: true
overview: 'VerifiedState publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Memory API, Observability API, and Verification API. Tagged areas include Artificial Intelligence, Platform, State Management, Agents, and Trusted Data.


  The VerifiedState catalog on APIs.io includes 1 Spectral governance ruleset.


  VerifiedState''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, pricing, support, and 19 more developer resources.'
plans:
- name: VerifiedState Plans Pricing
  plan_count: 3
  slug: verifiedstate-ai-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: VerifiedState API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: verifiedstate-ai-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.37
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 54.7
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: VerifiedState Authentication
  slug: verifiedstate-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: VerifiedState Domain Security
  slug: verifiedstate-ai-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: verifiedstate-ai-memory-ingest-and-query
  slug: verifiedstate-ai-memory-ingest-and-query
  url: https://artifacts.apis.io/verifiedstate-ai/skills/verifiedstate-ai-memory-ingest-and-query.md
slug: verifiedstate-ai
tags:
- Artificial Intelligence
- Platform
- State Management
- Agents
- Trusted Data
website: https://verifiedstate.ai/
---
