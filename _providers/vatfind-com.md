---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: VATFind Agentic Access
  operation_count: 19
  slug: vatfind-com-agentic-access
  summary_line: 19 operations · 5 acting
api_count: 1
apis:
- baseURL: https://vatfind.com/v1
  baseurl_source: declared
  description: Independent format, registry, authority, and company-status findings.
  name: VATFind Checks API
  slug: vatfind-com-checks-api
- baseURL: https://vatfind.com/v1
  baseurl_source: declared
  description: Company search and VATFind-scoped company snapshots.
  name: VATFind Companies API
  slug: vatfind-com-companies-api
- baseURL: https://vatfind.com/v1
  baseurl_source: declared
  description: Public country and identifier capabilities.
  name: VATFind Countries API
  slug: vatfind-com-countries-api
- baseURL: https://vatfind.com/v1
  baseurl_source: declared
  description: Public API discovery and transport metadata.
  name: VATFind Meta API
  slug: vatfind-com-meta-api
- baseURL: https://vatfind.com/v1
  baseurl_source: declared
  description: Scheduled company-record rechecks, material change events, and signed webhook delivery. Monitoring does not imply live tax-authority status.
  name: VATFind Monitoring API
  slug: vatfind-com-monitoring-api
- baseURL: https://vatfind.com/v1
  baseurl_source: declared
  description: Environment-scoped API, MCP, and monitoring usage.
  name: VATFind Usage API
  slug: vatfind-com-usage-api
artifact_total: 21
asyncapis:
- description: ''
  name: Vatfind Com Webhooks
  slug: vatfind-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/vatfind-com/capabilities/vatfind-com-capability-edges.yml
  title: VATFind Business Capability Map
  type: CapabilityMap
  url: capabilities/vatfind-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vatfind-com/agentic-access/vatfind-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vatfind-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vatfind-com/plans/vatfind-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vatfind-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vatfind-com/rules/vatfind-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vatfind-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vatfind-com/json-ld/vatfind-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vatfind-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vatfind-com/vocabulary/vatfind-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vatfind-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vatfind-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vatfind-com/asyncapi/vatfind-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vatfind-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vatfind-com/data-model/vatfind-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vatfind-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/vatfind-com/conventions/vatfind-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vatfind-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/vatfind-com/conventions/vatfind-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vatfind-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vatfind-com/authentication/vatfind-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vatfind-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/vatfind-com/errors/vatfind-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vatfind-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vatfind-com/conformance/vatfind-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vatfind-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vatfind-com/llms/vatfind-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vatfind-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/vatfind-com/well-known/vatfind-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vatfind-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vatfind-com/hosts/vatfind-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vatfind-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vatfind-com/vendors/vatfind-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vatfind-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://vatfind.com/dashboard/support
- group: start
  title: ''
  type: SignUp
  url: https://vatfind.com/auth/sign-up?return_to=%2Fdashboard
- group: auth
  title: ''
  type: Security
  url: https://vatfind.com/security
- group: company
  title: ''
  type: Blog
  url: https://vatfind.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://vatfind.com/agents
- group: auth
  href: https://artifacts.apis.io/vatfind-com/security/vatfind-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vatfind-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vatfind-com/security/vatfind-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vatfind-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vatfind.com/
- group: docs
  title: ''
  type: Documentation
  url: https://vatfind.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://vatfind.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://vatfind.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vatfind.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vatfind.com/legal
created: '2026-11-27'
description: VATFind provides a VAT number lookup service and company VAT verification API. It enables users and AI agents to resolve company identities, retrieve tax IDs, and monitor VAT status changes. Use cases include onboarding KYC, supplier verification, financial compliance, and data enrichment for payments and tax reporting. The platform offers API and MCP access with paid plans, supporting bulk data feeds and real‑time checks.
json_schemas:
- name: Check
  property_count: 18
  slug: vatfind-com-check
- name: Company
  property_count: 16
  slug: vatfind-com-company
- name: CountryCapability
  property_count: 5
  slug: vatfind-com-country-capability
- name: MonitorEvent
  property_count: 11
  slug: vatfind-com-monitor-event
- name: Monitor
  property_count: 23
  slug: vatfind-com-monitor
- name: UsageSummary
  property_count: 8
  slug: vatfind-com-usage-summary
jsonld:
- class_count: 32
  name: Vatfind Com Context
  property_count: 98
  slug: vatfind-com-context
layout: provider
modified: '2026-11-27'
name: VATFind
nav: Providers
network: true
overview: 'VATFind publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Checks API, Companies API, Countries API, and 3 more. Tagged areas include Company, VAT, Lookup, Compliance, and Data.


  The VATFind catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  VATFind''s developer surface includes authentication, support, signup flow, engineering blog, getting-started guide, documentation, API reference, and 24 more developer resources.'
plans:
- name: VATFind Plans Pricing
  plan_count: 6
  slug: vatfind-com-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: VATFind API Rules
  rule_count: 65
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 1
  slug: vatfind-com-rules
score:
  band: strong
  composite: 55.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.49
  coverage:
    artifact_dirs: 26
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.6
    developer_ergonomics: 52.8
    discoverability: 69.6
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: VATFind Authentication
  slug: vatfind-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: VATFind Domain Security
  slug: vatfind-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: VATFind Vulnerability Disclosure
  slug: vatfind-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: vatfind-com-main
  slug: vatfind-com-main
  url: https://artifacts.apis.io/vatfind-com/skills/vatfind-com-main.md
slug: vatfind-com
tags:
- Company
- VAT
- Lookup
- Compliance
- Data
website: https://vatfind.com/
---
