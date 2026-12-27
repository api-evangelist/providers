---
access_model:
  confidence: low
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
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/viridis-security-com/mcp/viridis-security-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/viridis-security-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/viridis-security-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/viridis-security-com/hosts/viridis-security-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/viridis-security-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://viridis-security.com/security
- group: auth
  href: https://artifacts.apis.io/viridis-security-com/security/viridis-security-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viridis-security-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://viridis-security.com/
- group: docs
  title: ''
  type: Documentation
  url: https://viridis-security.com/about
- group: operate
  title: ''
  type: Support
  url: https://viridis-security.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://viridis-security.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://viridis-security.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://viridis-security.com/services
- group: commercial
  href: https://artifacts.apis.io/viridis-security-com/terms/viridis-security-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/viridis-security-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/viridis-security-com/privacy/viridis-security-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/viridis-security-com-privacy-policy.yml
coverage:
  checked: '2026-10-30'
  detail: The provider's website contains no developer program or API documentation.
  evidence:
  - status: 200
    url: https://viridis-security.com/
  reason: no-developer-program
  state: none
created: '2026-10-29'
description: Viridis Security provides security assessments for AI agents and MCP (Machine Control Protocol) systems. Their services include agent resilience assessments, authority and architecture reviews, AI control‑boundary reviews, and vulnerability evidence reviews. They offer a proof‑of‑work middleware product called Maxwell’s Defense and publish research on AI agent security. The company helps customers understand risks, choose controls, and obtain inspectable evidence with clear limits.
image: https://viridis-security.com/og.png
layout: provider
modified: '2026-10-29'
name: viridis-security-com
nav: Providers
network: true
overview: 'viridis-security-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Security, Assessment, Cybersecurity, and MCP.


  viridis-security-com''s developer surface includes documentation, support, getting-started guide, and 10 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 17.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.57
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 51.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.6
  provenance:
    conformance: unknown
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/viridis-security-com/viridis-security-com-2026-11-03T145827.png
security:
- kind: authentication
  name: viridis-security-com Authentication
  slug: viridis-security-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: viridis-security-com Domain Security
  slug: viridis-security-com-domain-security
  summary_line: TLSv1.3
slug: viridis-security-com
tags:
- Company
- AI Security
- Assessment
- Cybersecurity
- MCP
website: https://viridis-security.com/
---
