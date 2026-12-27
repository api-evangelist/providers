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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Managed Control Plane API for Google Ad Manager, documented at the MCP docs.
  name: OrbiAds MCP API
  slug: orbiads-mcp-api
- description: 'OrbiAds API as documented publicly: 63 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: OrbiAds API
  slug: orbiads-com-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/orbiads-com/capabilities/orbiads-com-capability-edges.yml
  title: OrbiAds Business Capability Map
  type: CapabilityMap
  url: capabilities/orbiads-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/orbiads-com/rate-limits/orbiads-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/orbiads-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/orbiads-com/plans/orbiads-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orbiads-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/orbiads-com/rules/orbiads-com-rules.yml
  title: ''
  type: Spectral
  url: rules/orbiads-com-rules.yml
- group: design
  href: https://artifacts.apis.io/orbiads-com/vocabulary/orbiads-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/orbiads-com-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/orbiads-com/cli/orbiads-com-cli.yml
  title: ''
  type: CLI
  url: cli/orbiads-com-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://orbiads.com/privacy
- group: auth
  href: https://artifacts.apis.io/orbiads-com/authentication/orbiads-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orbiads-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/orbiads-com/conformance/orbiads-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orbiads-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/orbiads-com/llms/orbiads-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orbiads-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/orbiads-com/well-known/orbiads-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/orbiads-com-security.txt
- group: agent
  href: https://artifacts.apis.io/orbiads-com/well-known/orbiads-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orbiads-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/orbiads-com/hosts/orbiads-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orbiads-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/orbiads-com/vendors/orbiads-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orbiads-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://orbiads.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://orbiads.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://orbiads.com/docs/mcp/quickstart
- group: auth
  href: https://artifacts.apis.io/orbiads-com/security/orbiads-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/orbiads-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/orbiads-com/security/orbiads-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbiads-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orbiads.com/
- group: docs
  title: ''
  type: Documentation
  url: https://orbiads.com/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://orbiads.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orbiads.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orbiads.com/privacy
coverage:
  checked: '2026-11-20'
  detail: Documentation is HTML only; no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 404
    url: https://api.orbiads.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: OrbiAds provides a hosted Managed Control Plane (MCP) for Google Ad Manager, enabling AI agents to create, deploy, and optimize advertising campaigns via natural language commands. The platform offers tools for campaign creation, line‑item management, reporting, and automation, targeting agencies, ad networks, and programmatic publishers. It includes a CLI, documentation, pricing plans, and a free credit tier for trial use.
image: https://orbiads.com/og-image.webp
layout: provider
modified: '2026-11-20'
name: OrbiAds
nav: Providers
network: true
overview: 'OrbiAds is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, MCP, Google Ad Manager, Artificial Intelligence, and Automation.


  The OrbiAds catalog on APIs.io includes 1 Spectral governance ruleset.


  OrbiAds'' developer surface includes CLI, authentication, changelog, getting-started guide, documentation, pricing, and 18 more developer resources.'
plans:
- name: OrbiAds Plans Pricing
  plan_count: 2
  slug: orbiads-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 4
  name: OrbiAds Rate Limits
  slug: orbiads-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: OrbiAds API Rules
  rule_count: 29
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 2
  slug: orbiads-com-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 40.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.48
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 20.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 10.7
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 52.4
  previous_composite: 42.5
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OrbiAds Authentication
  slug: orbiads-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OrbiAds Domain Security
  slug: orbiads-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: OrbiAds Vulnerability Disclosure
  slug: orbiads-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: orbiads-com
tags:
- Advertising
- MCP
- Google Ad Manager
- Artificial Intelligence
- Automation
website: https://orbiads.com/
---
