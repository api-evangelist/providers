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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.roryplans.ai/
- group: agent
  href: https://artifacts.apis.io/roryplans-ai/well-known/roryplans-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roryplans-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/roryplans-ai/hosts/roryplans-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roryplans-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/roryplans-ai/vendors/roryplans-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roryplans-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.roryplans.ai/security
- group: auth
  href: https://artifacts.apis.io/roryplans-ai/security/roryplans-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/roryplans-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/roryplans-ai/security/roryplans-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/roryplans-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/roryplans-ai/security/roryplans-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roryplans-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roryplans.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.roryplans.ai/documentation
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.roryplans.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.roryplans.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.roryplans.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.roryplans.ai/terms-of-service
coverage:
  checked: '2026-11-23'
  detail: OpenAPI spec request redirects to login page, indicating authentication required.
  evidence:
  - status: 307
    url: https://www.roryplans.ai/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-23'
description: RoryPlans provides a cloud office platform that combines human workflow with AI agents to automate and orchestrate tasks across tools. The service offers a unified workspace where teams can create, manage, and execute AI‑driven agents that handle repetitive processes, integrate with existing software, and maintain governance to prevent unmanaged AI usage. It targets enterprises seeking to streamline project planning, execution, and collaboration through AI augmentation.
layout: provider
modified: '2026-11-23'
name: RoryPlans
nav: Providers
network: true
overview: 'RoryPlans is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Governance, and Process Orchestration.


  RoryPlans'' developer surface includes documentation, engineering blog, and 12 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 14.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.48
  coverage:
    artifact_dirs: 10
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 35.7
    operational_transparency: 9.5
  previous_composite: 17.5
  provenance:
    mcp: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RoryPlans Domain Security
  slug: roryplans-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RoryPlans Vulnerability Disclosure
  slug: roryplans-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: RoryPlans Trust Center
  slug: roryplans-ai-trust-center
  summary_line: SOC 2, ISO 27001
slug: roryplans-ai
tags:
- AI Agents
- Governance
- Process Orchestration
website: https://roryplans.ai/
---
