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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 69
  human_in_the_loop: 6
  name: hydracept-com Agentic Access
  operation_count: 135
  slug: hydracept-com-agentic-access
  summary_line: 135 operations · 69 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.hydracept.com
  baseurl_source: declared
  conformant_ops: 0
  description: The public_api API from hydracept-com — 115 operation(s) for public_api.
  name: hydracept-com Public API
  slug: hydracept-com-public-api-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/hydracept-com/capabilities/hydracept-com-capability-edges.yml
  title: hydracept-com Business Capability Map
  type: CapabilityMap
  url: capabilities/hydracept-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hydracept-com/agentic-access/hydracept-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hydracept-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/hydracept-com/plans/hydracept-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hydracept-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hydracept-com/rules/hydracept-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hydracept-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hydracept-com/json-ld/hydracept-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hydracept-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hydracept-com/vocabulary/hydracept-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hydracept-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hydracept-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hydracept-com/data-model/hydracept-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hydracept-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/hydracept-com/cli/hydracept-com-cli.yml
  title: ''
  type: CLI
  url: cli/hydracept-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/hydracept-com/changelog/hydracept-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hydracept-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/hydracept-com/conventions/hydracept-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hydracept-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/hydracept-com/conventions/hydracept-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hydracept-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://hydracept.com/trust
- group: auth
  href: https://artifacts.apis.io/hydracept-com/security/hydracept-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/hydracept-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hydracept-com/authentication/hydracept-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hydracept-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/hydracept-com/lifecycle/hydracept-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hydracept-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hydracept-com/errors/hydracept-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hydracept-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hydracept-com/conformance/hydracept-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hydracept-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hydracept-com/llms/hydracept-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hydracept-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/hydracept-com/mcp/hydracept-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hydracept-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/hydracept-com/well-known/hydracept-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hydracept-com-security.txt
- group: agent
  href: https://artifacts.apis.io/hydracept-com/well-known/hydracept-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hydracept-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hydracept-com/hosts/hydracept-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hydracept-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hydracept-com/vendors/hydracept-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hydracept-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/hydracept-com/packages/hydracept-com-packages.yml
  title: ''
  type: SDKs
  url: packages/hydracept-com-packages.yml
- group: build
  href: https://artifacts.apis.io/hydracept-com/packages/hydracept-com-packages.yml
  title: ''
  type: Packages
  url: packages/hydracept-com-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://hydracept.com/changelog/
- group: auth
  href: https://artifacts.apis.io/hydracept-com/security/hydracept-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hydracept-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hydracept-com/security/hydracept-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hydracept-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hydracept-com/security/hydracept-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hydracept-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hydracept.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hydracept.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hydracept.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://hydracept.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hydracept.com/privacy.html
- group: start
  title: ''
  type: SignUp
  url: https://hydracept.com/start
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hydracept.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hydracept.com/terms.html
- group: docs
  title: ''
  type: APIReference
  url: https://hydracept.com/openapi/hydracept-v1.json
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zencodeinc
- group: commercial
  href: https://artifacts.apis.io/hydracept-com/terms/hydracept-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hydracept-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hydracept-com/privacy/hydracept-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hydracept-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hydracept-com/eligibility/hydracept-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hydracept-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hydracept-com/ai-preferences/hydracept-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hydracept-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hydracept-com/data-license/hydracept-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hydracept-com-data-license.yml
created: '2026-10-30'
description: Run external AI capabilities from one API—for software teams and coding agents. Durable jobs, artifacts, execution receipts, BYOK, and managed billing. Eligible durable text jobs run at 50% of standard token rates.
finops:
- has_sources: true
  method: derived
  name: hydracept-com Finops
  primary_unit: ''
  service_category: ''
  slug: hydracept-com-finops
  template: true
image: https://hydracept.com/og-card.png
json_schemas:
- name: CapabilityInvokeRequest
  property_count: 19
  slug: hydracept-com-capability-invoke-request
- name: CapabilityJobRequest
  property_count: 18
  slug: hydracept-com-capability-job-request
- name: HydraceptInvocationResult
  property_count: 22
  slug: hydracept-com-hydracept-invocation-result
- name: HydraceptJob
  property_count: 28
  slug: hydracept-com-hydracept-job
- name: HydraceptReceipt
  property_count: 27
  slug: hydracept-com-hydracept-receipt
- name: PublicCapabilityDescriptor
  property_count: 27
  slug: hydracept-com-public-capability-descriptor
jsonld:
- class_count: 120
  name: Hydracept Com Context
  property_count: 373
  slug: hydracept-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.hydracept.com.
  name: hydracept-com MCP Server
  slug: hydracept-com-mcp-yml
modified: '2026-10-30'
name: hydracept-com
nav: Providers
network: true
overview: 'hydracept-com publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Company, Artificial Intelligence, External Capabilities, Durable Jobs, and Billing.


  The hydracept-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  hydracept-com''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, pricing, signup flow, and 38 more developer resources.'
plans:
- name: hydracept-com Plans Pricing
  plan_count: 4
  slug: hydracept-com-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: hydracept-com Rate Limits
  slug: hydracept-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: hydracept-com API Rules
  rule_count: 16
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 4
  slug: hydracept-com-rules
score:
  band: exemplar
  composite: 67.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.38
  coverage:
    artifact_dirs: 45
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 35.6
    contract_quality: 68.1
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hydracept-com/hydracept-com-2026-11-03T133545.png
security:
- kind: authentication
  name: hydracept-com Authentication
  slug: hydracept-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: hydracept-com Domain Security
  slug: hydracept-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: hydracept-com Vulnerability Disclosure
  slug: hydracept-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: hydracept-com Trust Center
  slug: hydracept-com-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: list-aliases
  slug: hydracept-com-list-aliases
  url: https://artifacts.apis.io/hydracept-com/skills/hydracept-com-list-aliases.md
slug: hydracept-com
tags:
- Company
- Artificial Intelligence
- External Capabilities
- Durable Jobs
- Billing
website: https://hydracept.com/
---
