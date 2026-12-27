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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: fizzl-eu Agentic Access
  operation_count: 2
  slug: fizzl-eu-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: 'The inkoper: one call buys the right paid x402 API for your agent, picked by the platform.'
  name: Fizzl Buy API
  slug: fizzl-buy-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/fizzl-eu/mcp/fizzl-eu-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/fizzl-eu-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fizzl-eu/agentic-access/fizzl-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fizzl-eu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fizzl-eu/rules/fizzl-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/fizzl-eu-rules.yml
- group: design
  href: https://artifacts.apis.io/fizzl-eu/errors/fizzl-eu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fizzl-eu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fizzl-eu/conformance/fizzl-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fizzl-eu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fizzl-eu/llms/fizzl-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fizzl-eu-llms.txt
- group: agent
  href: https://artifacts.apis.io/fizzl-eu/well-known/fizzl-eu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fizzl-eu-well-known.yml
- group: other
  href: https://artifacts.apis.io/fizzl-eu/hosts/fizzl-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fizzl-eu-hosts.yml
- group: other
  href: https://artifacts.apis.io/fizzl-eu/vendors/fizzl-eu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fizzl-eu-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fizzl.eu/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fizzl.eu/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Fizzl13
- group: auth
  href: https://artifacts.apis.io/fizzl-eu/security/fizzl-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fizzl-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fizzl.eu/
- group: docs
  title: ''
  type: Documentation
  url: https://fizzl.eu/guides/
- group: commercial
  href: https://artifacts.apis.io/fizzl-eu/terms/fizzl-eu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fizzl-eu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fizzl-eu/privacy/fizzl-eu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fizzl-eu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fizzl-eu/eligibility/fizzl-eu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fizzl-eu-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fizzl-eu/ai-preferences/fizzl-eu-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fizzl-eu-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fizzl-eu/data-license/fizzl-eu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fizzl-eu-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fizzl13/fizzl-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fizzl13/x402-doctor
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fizzl13/x402-examples
created: '2026-10-29'
description: Fizzl provides a suite of tools that enable AI agents to make and verify payments autonomously. By checking payments before an agent signs them and after responses, Fizzl ensures safe transactions across multiple payment networks without requiring API keys. The platform offers live services, a wallet, and a marketplace of over 50,000 paid endpoints, supporting AI-driven applications in finance, data retrieval, and more.
image: https://fizzl.eu/og-image.jpg?v=4
layout: provider
modified: '2026-10-29'
name: fizzl-eu
nav: Providers
network: true
overview: 'fizzl-eu is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Payments, Automation, Tools, and Platform.


  The fizzl-eu catalog on APIs.io includes 1 Spectral governance ruleset.


  fizzl-eu''s developer surface includes documentation and 22 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: fizzl-eu API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: fizzl-eu-rules
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 19.5
      score: 17.0
      weight: 0.15
    base: 19.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.43
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fizzl-eu/fizzl-eu-2026-11-03T132116.png
security:
- kind: domain-security
  name: fizzl-eu Domain Security
  slug: fizzl-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fizzl-eu
tags:
- Artificial Intelligence
- Payments
- Automation
- Tools
- Platform
website: https://fizzl.eu/
---
