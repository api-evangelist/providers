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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: true
    oss_license_coverage: full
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
  score: 37.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: CodeRifts Agentic Access
  operation_count: 3
  slug: coderifts-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: API for CodeRifts platform providing verification and compliance endpoints.
  name: CodeRifts API
  slug: coderifts-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/coderifts/agentic-access/coderifts-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coderifts-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/coderifts/plans/coderifts-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coderifts-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coderifts/rules/coderifts-rules.yml
  title: ''
  type: Spectral
  url: rules/coderifts-rules.yml
- group: design
  href: https://artifacts.apis.io/coderifts/vocabulary/coderifts-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coderifts-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://coderifts.com/trust-center/
- group: auth
  href: https://artifacts.apis.io/coderifts/security/coderifts-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/coderifts-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/coderifts/errors/coderifts-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coderifts-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coderifts/conformance/coderifts-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coderifts-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coderifts/llms/coderifts-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coderifts-llms.txt
- group: other
  href: https://artifacts.apis.io/coderifts/a2a/coderifts-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/coderifts-a2a.yml
- group: agent
  href: https://artifacts.apis.io/coderifts/mcp/coderifts-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coderifts-mcp.yml
- group: auth
  href: https://artifacts.apis.io/coderifts/well-known/coderifts-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coderifts-security.txt
- group: agent
  href: https://artifacts.apis.io/coderifts/well-known/coderifts-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coderifts-well-known.yml
- group: other
  href: https://artifacts.apis.io/coderifts/hosts/coderifts-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coderifts-hosts.yml
- group: other
  href: https://artifacts.apis.io/coderifts/vendors/coderifts-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coderifts-vendors.yml
- group: build
  href: https://artifacts.apis.io/coderifts/packages/coderifts-packages.yml
  title: ''
  type: SDKs
  url: packages/coderifts-packages.yml
- group: build
  href: https://artifacts.apis.io/coderifts/packages/coderifts-packages.yml
  title: ''
  type: Packages
  url: packages/coderifts-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coderifts.com/terms/
- group: start
  title: ''
  type: SignUp
  url: https://app.coderifts.com/api/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coderifts.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coderifts
- group: operate
  title: ''
  type: ChangeLog
  url: https://coderifts.com/releases/transcripts/
- group: start
  title: ''
  type: GettingStarted
  url: https://coderifts.com/agents/quickstart/
- group: docs
  title: ''
  type: APIReference
  url: https://app.coderifts.com/api/docs
- group: auth
  href: https://artifacts.apis.io/coderifts/authentication/coderifts-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coderifts-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coderifts/security/coderifts-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/coderifts-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/coderifts/security/coderifts-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coderifts-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coderifts/security/coderifts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coderifts-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coderifts.com/
- group: docs
  title: ''
  type: Documentation
  url: https://coderifts.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://coderifts.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://coderifts.com/faq/
- group: company
  title: ''
  type: Blog
  url: https://coderifts.com/blog/
- group: commercial
  href: https://artifacts.apis.io/coderifts/terms/coderifts-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coderifts-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coderifts/privacy/coderifts-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coderifts-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/coderifts/ai-preferences/coderifts-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coderifts-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coderifts/api-governance
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coderifts/gemini-cli-extension
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coderifts/template
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://coderifts.com/.well-known/agent-skills/index.json
created: '2026-10-16'
description: CodeRifts provides a platform for verifying and documenting AI-driven actions. It offers a guarded tool table, action verification APIs, and detailed documentation for developers to integrate provenance and compliance checks into their workflows. The service includes a web interface, API endpoints, pricing plans, and open-source tooling to ensure transparent decision-making for AI agents.
finops:
- has_sources: true
  method: derived
  name: CodeRifts Finops
  primary_unit: subscription
  service_category: ''
  slug: coderifts-finops
  template: false
image: https://coderifts.com/assets/brand/og-template.png
layout: provider
mcp_servers:
- description: Remote MCP server at coderifts.com requiring an API key.
  name: CodeRifts MCP Server
  slug: coderifts-mcp-yml
modified: '2026-10-16'
name: CodeRifts
nav: Providers
network: true
overview: 'CodeRifts is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Verification, Compliance, and Platform.


  The CodeRifts catalog on APIs.io includes 1 Spectral governance ruleset.


  CodeRifts'' developer surface includes signup flow, changelog, getting-started guide, API reference, authentication, documentation, pricing, and 33 more developer resources.'
plans:
- name: CodeRifts Plans Pricing
  plan_count: 3
  slug: coderifts-plans-pricing
- name: CodeRifts Price Estimates
  plan_count: 0
  slug: coderifts-price-estimates
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: CodeRifts API Rules
  rule_count: 5
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 1
  slug: coderifts-rules
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 45.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.82
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 59.8
    discoverability: 85.0
    operational_transparency: 28.6
  previous_composite: 47.8
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coderifts/coderifts-2026-11-03T124725.png
security:
- kind: authentication
  name: CodeRifts Authentication
  slug: coderifts-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: CodeRifts Domain Security
  slug: coderifts-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CodeRifts Vulnerability Disclosure
  slug: coderifts-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: CodeRifts Trust Center
  slug: coderifts-trust-center
  summary_line: GDPR
slug: coderifts
tags:
- Company
- Artificial Intelligence
- Verification
- Compliance
- Platform
website: https://coderifts.com/
---
