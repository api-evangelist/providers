---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: auth
  title: ''
  type: Compliance
  url: https://decawork.ai/trust
- group: design
  href: https://artifacts.apis.io/decawork/conformance/decawork-conformance.yml
  title: ''
  type: Conformance
  url: conformance/decawork-conformance.yml
- group: auth
  href: https://artifacts.apis.io/decawork/well-known/decawork-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/decawork-security.txt
- group: agent
  href: https://artifacts.apis.io/decawork/well-known/decawork-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/decawork-well-known.yml
- group: other
  href: https://artifacts.apis.io/decawork/hosts/decawork-hosts.yml
  title: ''
  type: Hosts
  url: hosts/decawork-hosts.yml
- group: other
  href: https://artifacts.apis.io/decawork/vendors/decawork-vendors.yml
  title: ''
  type: Vendors
  url: vendors/decawork-vendors.yml
- group: auth
  href: https://artifacts.apis.io/decawork/security/decawork-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/decawork-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/decawork/security/decawork-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/decawork-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/decawork/security/decawork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/decawork-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://decawork.ai/
- group: auth
  title: ''
  type: Security
  url: https://decawork.ai/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://decawork.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://decawork.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://portal.decawork.ai/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/decawork
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/decawork-ai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/decawork
coverage:
  checked: '2026-12-15'
  detail: Decawork's site describes routing agent API requests and MCP tool calls through its gateway, but publishes no API reference, contract or llms.txt; the only product surface is portal.decawork.ai, which 307-redirects to a customer login, and its GitHub org holds only a .github repo.
  evidence:
  - status: 307
    url: https://portal.decawork.ai/
  - status: 200
    url: https://portal.decawork.ai/login
  - status: 200
    url: https://decawork.ai/
  - status: 404
    url: https://decawork.ai/docs
  - status: 404
    url: https://decawork.ai/openapi.json
  - status: 404
    url: https://decawork.ai/llms.txt
  - status: 200
    url: https://github.com/decawork
  reason: customer-only-docs
  state: gated
created: '2026-12-15'
description: Decawork (Y Combinator Summer 2026, San Francisco) trains small, company-specific AI models that approve AI agent actions in real time, using company policies written in plain English, the agent's current task context, and its past actions. Teams route agent API requests and MCP tool calls through the Decawork gateway to keep an agent registry with owners and activity, grant access for the task at hand and revoke it when the task is done, and define when a human must step in. Access to the product is through a gated customer portal; no public API documentation is published.
image: https://decawork.ai/opengraph-image.png
layout: provider
modified: '2026-12-15'
name: Decawork
nav: Providers
network: true
overview: Decawork is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Agent Security, Access Control, and Policy Enforcement.
plans:
- name: Decawork Plans Pricing
  plan_count: 0
  slug: decawork-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Decawork Rate Limits
  slug: decawork-rate-limits
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.19
      facet: regulatory
      mean: 15.1
      score: 29.7
      weight: 0.15
    base: 18.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.2
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.4
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Decawork Domain Security
  slug: decawork-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Decawork Vulnerability Disclosure
  slug: decawork-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Decawork Trust Center
  slug: decawork-trust-center
  summary_line: SOC 2
slug: decawork
tags:
- Company
- AI Agents
- Agent Security
- Access Control
- Policy Enforcement
- MCP
- Artificial Intelligence
website: https://decawork.ai/
---
