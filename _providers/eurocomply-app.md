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
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Machine-readable API exposing tool definitions for EuroComply platform.
  name: EuroComply MCP API
  slug: eurocomply-mcp-api
artifact_total: 8
common:
- group: auth
  title: ''
  type: Compliance
  url: https://eurocomply.app/vendors
- group: auth
  href: https://artifacts.apis.io/eurocomply-app/security/eurocomply-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/eurocomply-app-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/eurocomply-app/llms/eurocomply-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eurocomply-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/eurocomply-app/mcp/eurocomply-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eurocomply-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/eurocomply-app/well-known/eurocomply-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eurocomply-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/eurocomply-app/hosts/eurocomply-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eurocomply-app-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eurocomply.app/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eurocomply.app/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://eurocomply.app/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://eurocomply.app/press
- group: start
  title: ''
  type: Login
  url: https://eurocomply.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://eurocomply.app/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://eurocomply.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://eurocomply.app/blog
- group: auth
  href: https://artifacts.apis.io/eurocomply-app/security/eurocomply-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/eurocomply-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/eurocomply-app/security/eurocomply-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eurocomply-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eurocomply-app/security/eurocomply-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eurocomply-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eurocomply.app/
- group: commercial
  href: https://artifacts.apis.io/eurocomply-app/terms/eurocomply-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eurocomply-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eurocomply-app/privacy/eurocomply-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eurocomply-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eurocomply-app/eligibility/eurocomply-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eurocomply-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eurocomply-app/ai-preferences/eurocomply-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eurocomply-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eurocomply-app/data-license/eurocomply-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eurocomply-app-data-license.yml
created: '2026-11-07'
description: EuroComply is an EU compliance software platform for SMEs, offering AI Act, GDPR, NIS2, DORA, CRA compliance in a Frankfurt‑hosted workspace built on EU infrastructure. Operated by Brevio Ventures from Porto, Portugal, it provides free GDPR tools and a paid starter plan to help businesses stay compliant with European regulations.
image: https://eurocomply.app/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at eurocomply.app.
  name: EuroComply MCP Server
  slug: eurocomply-app-mcp-yml
modified: '2026-11-07'
name: EuroComply
nav: Providers
network: true
overview: 'EuroComply is listed with 1 API on the [APIs.io](https://apis.io/) network: MCP API. Tagged areas include AI Act, GDPR, NIS2, DORA, and RegTech.


  EuroComply''s developer surface includes pricing, documentation, changelog, engineering blog, and 19 more developer resources.'
plans:
- name: EuroComply Plans Pricing
  plan_count: 0
  slug: eurocomply-app-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: EuroComply Rate Limits
  slug: eurocomply-app-rate-limits
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 15.1
      score: 21.3
      weight: 0.15
    base: 28.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.66
  coverage:
    artifact_dirs: 28
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 47.9
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 5.8
    discoverability: 86.7
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.7
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EuroComply Authentication
  slug: eurocomply-app-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: EuroComply Domain Security
  slug: eurocomply-app-domain-security
  summary_line: DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: EuroComply Vulnerability Disclosure
  slug: eurocomply-app-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: EuroComply Trust Center
  slug: eurocomply-app-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: eurocomply-app
tags:
- AI Act
- GDPR
- NIS2
- DORA
- RegTech
website: https://eurocomply.app/
---
