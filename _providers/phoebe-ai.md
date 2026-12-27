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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for WithCoral platform providing AI services.
  name: Coral API
  slug: coral-api
- description: 'Phoebe API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-10-22); not the provider''s own document.'
  name: Phoebe API
  slug: phoebe-ai-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/phoebe-ai/plans/phoebe-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/phoebe-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/phoebe-ai/rules/phoebe-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/phoebe-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/phoebe-ai/vocabulary/phoebe-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/phoebe-ai-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/phoebe-ai/authentication/phoebe-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/phoebe-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/phoebe-ai/conformance/phoebe-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/phoebe-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/phoebe-ai/llms/phoebe-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/phoebe-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/phoebe-ai/mcp/phoebe-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/phoebe-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/phoebe-ai/well-known/phoebe-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/phoebe-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/phoebe-ai/well-known/phoebe-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/phoebe-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/phoebe-ai/hosts/phoebe-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/phoebe-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/phoebe-ai/vendors/phoebe-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/phoebe-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://withcoral.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://withcoral.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://withcoral.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://withcoral.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/withcoral/coral-releases/releases
- group: company
  title: ''
  type: Blog
  url: https://withcoral.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://withcoral.com/docs/reference/configuration
- group: start
  title: ''
  type: GettingStarted
  url: https://withcoral.com/docs/getting-started/install-locally
- group: auth
  href: https://artifacts.apis.io/phoebe-ai/security/phoebe-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phoebe-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withcoral.com
- group: commercial
  href: https://artifacts.apis.io/phoebe-ai/terms/phoebe-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/phoebe-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/phoebe-ai/privacy/phoebe-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/phoebe-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/phoebe-ai/eligibility/phoebe-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/phoebe-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/phoebe-ai/ai-preferences/phoebe-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/phoebe-ai-ai-preferences.yml
created: '2026-10-22'
description: Phoebe Technology Limited provides Coral, a trusted execution layer that enables enterprise AI agents to interact with sensitive systems. It adds permission controls, reusable workflows and efficiency optimizations for developers and organizations using AI agents. Coral connects directly to SaaS APIs and databases without requiring data migration.
image: https://withcoral.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at withcoral.com.
  name: Phoebe MCP Server
  slug: phoebe-ai-mcp-yml
modified: '2026-10-22'
name: Phoebe
nav: Providers
network: true
overview: 'Phoebe is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Machine Learning, Platform, Ethics, and Enterprise.


  The Phoebe catalog on APIs.io includes 1 Spectral governance ruleset.


  Phoebe''s developer surface includes authentication, pricing, documentation, changelog, engineering blog, API reference, getting-started guide, and 18 more developer resources.'
plans:
- name: Phoebe Plans Pricing
  plan_count: 2
  slug: phoebe-ai-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Phoebe API Rules
  rule_count: 8
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 1
  slug: phoebe-ai-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 35.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.96
  coverage:
    artifact_dirs: 20
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 41.9
    discoverability: 76.7
    operational_transparency: 23.8
  previous_composite: 37.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/phoebe-ai/phoebe-ai-2026-11-03T141154.png
security:
- kind: authentication
  name: Phoebe Authentication
  slug: phoebe-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Phoebe Domain Security
  slug: phoebe-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: phoebe-ai
tags:
- Artificial Intelligence
- Machine Learning
- Platform
- Ethics
- Enterprise
website: https://withcoral.com
---
