---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: hanria-ai Agentic Access
  operation_count: 1
  slug: hanria-ai-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Check a proposed agent action against an operator-authored mandate.
  name: Check
  slug: check
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/hanria-ai/mcp/hanria-ai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/hanria-ai-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hanria-ai/agentic-access/hanria-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hanria-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hanria-ai/rules/hanria-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/hanria-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/hanria-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hanria-ai/conformance/hanria-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hanria-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hanria-ai/llms/hanria-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hanria-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/hanria-ai/a2a/hanria-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hanria-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/hanria-ai/well-known/hanria-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hanria-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/hanria-ai/hosts/hanria-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hanria-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/hanria-ai/vendors/hanria-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hanria-ai-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://hanria.ai/guides/
- group: auth
  href: https://artifacts.apis.io/hanria-ai/security/hanria-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hanria-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hanria.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://hanria.ai/developers/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hanria.ai/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://hanria.ai/how-it-works/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hanria.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hanria.ai/privacy/
- group: commercial
  href: https://artifacts.apis.io/hanria-ai/terms/hanria-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hanria-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hanria-ai/privacy/hanria-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hanria-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hanria-ai/eligibility/hanria-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hanria-ai-eligibility.yml
created: '2026-10-30'
description: HANRIA provides a decision point for agent commerce, enabling verification of AI agents' identities, mandates, and payment eligibility before actions are taken. It offers a mandate check, runtime enforcement, independent review, and record carrying to ensure accountability and compliance. The platform protects users from unauthorized agent actions and maintains transparent audit trails.
image: https://hanria.ai/brand/hanria-h.svg
layout: provider
modified: '2026-10-30'
name: hanria-ai
nav: Providers
network: true
overview: 'hanria-ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Agents, Identity, Verification, and Payments.


  The hanria-ai catalog on APIs.io includes 1 Spectral governance ruleset.


  hanria-ai''s developer surface includes API reference, documentation, getting-started guide, and 18 more developer resources.'
plans:
- name: hanria-ai Plans Pricing
  plan_count: 0
  slug: hanria-ai-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: hanria-ai Rate Limits
  slug: hanria-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: hanria-ai API Rules
  rule_count: 8
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 1
  slug: hanria-ai-rules
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 19.5
      score: 11.3
      weight: 0.15
    base: 23.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.69
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 43.5
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hanria-ai/hanria-ai-2026-11-03T133145.png
security:
- kind: authentication
  name: hanria-ai Authentication
  slug: hanria-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: hanria-ai Domain Security
  slug: hanria-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: check-action
  slug: hanria-ai-check-action
  url: https://artifacts.apis.io/hanria-ai/skills/hanria-ai-check-action.md
slug: hanria-ai
tags:
- Artificial Intelligence
- Agents
- Identity
- Verification
- Payments
- Compliance
- Company
website: https://hanria.ai/
---
