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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 14.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ARC-Relay API provides email forwarding, ARC sealing, SRS rewriting, and related tools.
  name: ARC-Relay API
  slug: arc-relay-api
artifact_total: 15
common:
- group: design
  href: https://artifacts.apis.io/arc-relay-com/rules/arc-relay-com-rules.yml
  title: ''
  type: Spectral
  url: rules/arc-relay-com-rules.yml
- group: design
  href: https://artifacts.apis.io/arc-relay-com/json-ld/arc-relay-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arc-relay-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/arc-relay-com/vocabulary/arc-relay-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arc-relay-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/arc-relay-com/conformance/arc-relay-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arc-relay-com-conformance.yml
- group: operate
  href: https://artifacts.apis.io/arc-relay-com/rate-limits/arc-relay-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arc-relay-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arc-relay-com/plans/arc-relay-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arc-relay-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/arc-relay-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/arc-relay-com/data-model/arc-relay-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arc-relay-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/arc-relay-com/security/arc-relay-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/arc-relay-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arc-relay-com/authentication/arc-relay-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arc-relay-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/arc-relay-com/errors/arc-relay-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arc-relay-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/arc-relay-com/llms/arc-relay-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arc-relay-com-llms.txt
- group: build
  href: https://artifacts.apis.io/arc-relay-com/mcp/arc-relay-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/arc-relay-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/arc-relay-com/mcp/arc-relay-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arc-relay-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/arc-relay-com/well-known/arc-relay-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arc-relay-com-security.txt
- group: agent
  href: https://artifacts.apis.io/arc-relay-com/well-known/arc-relay-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arc-relay-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/arc-relay-com/hosts/arc-relay-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arc-relay-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/arc-relay-com/vendors/arc-relay-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arc-relay-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/arc-relay-com/security/arc-relay-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arc-relay-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arc-relay-com/security/arc-relay-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arc-relay-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arc-relay.com/
- group: docs
  title: ''
  type: Documentation
  url: https://arc-relay.com/docs.html
- group: docs
  title: ''
  type: APIReference
  url: https://arc-relay.com/developers.html
- group: start
  title: ''
  type: GettingStarted
  url: https://arc-relay.com/docs.html
- group: commercial
  title: ''
  type: Pricing
  url: https://arc-relay.com/pricing.html
- group: company
  title: ''
  type: Blog
  url: https://arc-relay.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arc-relay.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arc-relay.com/privacy.html
- group: start
  title: ''
  type: SignUp
  url: https://arc-relay.com/signup.html
- group: auth
  href: https://artifacts.apis.io/arc-relay-com/security/arc-relay-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arc-relay-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arc-relay-com/security/arc-relay-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arc-relay-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arc-relay.com/
- group: commercial
  href: https://artifacts.apis.io/arc-relay-com/terms/arc-relay-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arc-relay-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arc-relay-com/privacy/arc-relay-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arc-relay-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arc-relay-com/eligibility/arc-relay-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arc-relay-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arc-relay-com/ai-preferences/arc-relay-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arc-relay-com-ai-preferences.yml
created: '2026-11-01'
description: ARC-Relay provides email forwarding for any address on your domain, featuring SRS-rewritten envelope senders and ARC seals that record SPF, DKIM, and DMARC verification results. The service includes DKIM signing, customizable sender rules, AI-powered auto-replies, and a REST API with MCP support. It offers free forever plans, paid tiers with higher limits, and prioritizes privacy and security.
image: https://arc-relay.com/og-image.png
jsonld:
- class_count: 2
  name: Arc Relay Com Context
  property_count: 18
  slug: arc-relay-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at arc-relay.com.
  name: ARC-Relay MCP Server
  slug: arc-relay-com-mcp-yml
modified: '2026-11-01'
name: ARC-Relay
nav: Providers
network: true
overview: 'ARC-Relay publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Forwarding, SRS, Arc, and Services.


  The ARC-Relay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ARC-Relay''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, signup flow, and 29 more developer resources.'
plans:
- name: ARC-Relay Plans Pricing
  plan_count: 3
  slug: arc-relay-com-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 4
  name: ARC-Relay Rate Limits
  slug: arc-relay-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: ARC-Relay API Rules
  rule_count: 55
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 3
  slug: arc-relay-com-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.62
  coverage:
    artifact_dirs: 35
    catalog_earned: 74.8
    catalog_earned_first_party: 24.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 12.7
    developer_ergonomics: 48.1
    discoverability: 85.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.6
  provenance:
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/arc-relay-com/arc-relay-com-2026-12-08T192723.png
security:
- kind: authentication
  name: ARC-Relay Authentication
  slug: arc-relay-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: ARC-Relay Domain Security
  slug: arc-relay-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ARC-Relay Vulnerability Disclosure
  slug: arc-relay-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 6
skills:
- name: check-dmarc
  slug: check-dmarc
  url: https://artifacts.apis.io/arc-relay-com/skills/check-dmarc.md
- name: check-email-health
  slug: check-email-health
  url: https://artifacts.apis.io/arc-relay-com/skills/check-email-health.md
- name: check-health
  slug: check-health
  url: https://artifacts.apis.io/arc-relay-com/skills/check-health.md
- name: check-spf
  slug: check-spf
  url: https://artifacts.apis.io/arc-relay-com/skills/check-spf.md
- name: network-leaderboard
  slug: network-leaderboard
  url: https://artifacts.apis.io/arc-relay-com/skills/network-leaderboard.md
- name: network-stats
  slug: network-stats
  url: https://artifacts.apis.io/arc-relay-com/skills/network-stats.md
slug: arc-relay-com
tags:
- Email
- Forwarding
- SRS
- Arc
- Services
website: https://arc-relay.com/
---
