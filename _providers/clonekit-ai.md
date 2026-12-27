---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://clonekit.ai/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: 'A small HTTP API for scripts, with the same rules as the MCP server: search kits, read kit details and files, request refunds, get upload links, manage the creator profile and organizations. Bearer AP'
  name: CloneKit REST API
  slug: clonekit-ai-api
- description: One remote Streamable HTTP MCP server serving every kit (search_kits, get_kit, get_file, start_run, buy, create_kit, publish_kit and more), with OAuth sign-in or a Bearer API key; tools/list without c
  name: CloneKit MCP Server
  slug: clonekit-ai-mcp
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/clonekit-ai/rate-limits/clonekit-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clonekit-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clonekit-ai/plans/clonekit-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clonekit-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clonekit-ai/rules/clonekit-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/clonekit-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/clonekit-ai/vocabulary/clonekit-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clonekit-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clonekit-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/clonekit-ai/cli/clonekit-ai-cli.yml
  title: ''
  type: CLI
  url: cli/clonekit-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/clonekit-ai/conventions/clonekit-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clonekit-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://clonekit.ai/security
- group: auth
  href: https://artifacts.apis.io/clonekit-ai/authentication/clonekit-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clonekit-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/clonekit-ai/errors/clonekit-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/clonekit-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/clonekit-ai/conformance/clonekit-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clonekit-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/clonekit-ai/overlays/clonekit-ai-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clonekit-ai-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/clonekit-ai/llms/clonekit-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clonekit-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/clonekit-ai/mcp/clonekit-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clonekit-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clonekit-ai/mcp/clonekit-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clonekit-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/clonekit-ai/well-known/clonekit-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clonekit-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/clonekit-ai/well-known/clonekit-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clonekit-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/clonekit-ai/hosts/clonekit-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clonekit-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/clonekit-ai/integrations/clonekit-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clonekit-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clonekit-ai/vendors/clonekit-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clonekit-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/clonekit-ai/packages/clonekit-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/clonekit-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/clonekit-ai/packages/clonekit-ai-packages.yml
  title: ''
  type: Packages
  url: packages/clonekit-ai-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://clonekit.ai/@franguzmanx/mostrador/changelog
- group: auth
  href: https://artifacts.apis.io/clonekit-ai/security/clonekit-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clonekit-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/clonekit-ai/security/clonekit-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clonekit-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clonekit-ai/security/clonekit-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clonekit-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clonekit.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://clonekit.ai/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://clonekit.ai/developers
- group: docs
  title: ''
  type: Guides
  url: https://clonekit.ai/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://clonekit.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://clonekit.ai/sign-up
- group: operate
  title: ''
  type: Support
  url: https://clonekit.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clonekit.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clonekit.ai/privacy
- group: auth
  title: ''
  type: Security
  url: https://clonekit.ai/security
- group: agent
  title: ''
  type: LlmsTxt
  url: https://clonekit.ai/llms.txt
- group: company
  title: ''
  type: Twitter
  url: https://x.com/clonekitai
- group: commercial
  href: https://artifacts.apis.io/clonekit-ai/terms/clonekit-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clonekit-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clonekit-ai/privacy/clonekit-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clonekit-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clonekit-ai/eligibility/clonekit-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clonekit-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clonekit-ai/ai-preferences/clonekit-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clonekit-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clonekit-ai/data-license/clonekit-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clonekit-ai-data-license.yml
created: '2026-11-04'
description: 'CloneKit (clonekit.ai) is a marketplace of ''kits'': expert playbooks written for AI. Experts package how they do a job as a kit, and a user''s own AI assistant finds, reads and runs it for their business with their own tools and accounts, then checks the work against the expert''s checks. CloneKit exposes every kit through one remote Streamable HTTP MCP server at https://clonekit.ai/mcp (OAuth sign-in or a Bearer API key), plus a read-only https://clonekit.ai/mcp/read endpoint and a clonekit-cli. Read kits are files the AI reads; run kits are steps the AI follows.'
image: https://clonekit.ai/icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at clonekit.ai requiring OAuth; 32 tools listed.
  name: CloneKit MCP Server
  slug: clonekit-mcp-server
modified: '2026-11-04'
name: CloneKit
nav: Providers
network: true
overview: 'CloneKit is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, Artificial Intelligence, AI Agents, MCP, and Marketplace.


  The CloneKit catalog on APIs.io includes 1 Spectral governance ruleset.


  CloneKit''s developer surface includes CLI, authentication, changelog, documentation, pricing, signup flow, support, and 36 more developer resources.'
plans:
- name: CloneKit Plans Pricing
  plan_count: 4
  slug: clonekit-ai-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: CloneKit Rate Limits
  slug: clonekit-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: CloneKit API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: clonekit-ai-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 48.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.4
  coverage:
    artifact_dirs: 28
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 52.9
    discoverability: 85.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CloneKit Authentication
  slug: clonekit-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CloneKit Domain Security
  slug: clonekit-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: CloneKit Vulnerability Disclosure
  slug: clonekit-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: CloneKit Trust Center
  slug: clonekit-ai-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: clonekit-find-a-kit
  slug: clonekit-ai-find-a-kit
  url: https://artifacts.apis.io/clonekit-ai/skills/clonekit-ai-find-a-kit.md
slug: clonekit-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- MCP
- Marketplace
- Playbooks
- Automation
website: https://clonekit.ai/
---
