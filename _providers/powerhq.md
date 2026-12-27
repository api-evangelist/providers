---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: PowerHQ Agentic Access
  operation_count: 1
  slug: powerhq-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: GraphQL API providing retail electricity plan data and enrollment URLs.
  name: PowerHQ Plan Data API
  slug: powerhq-plan-data-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/powerhq/agentic-access/powerhq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/powerhq-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/powerhq/rules/powerhq-rules.yml
  title: ''
  type: Spectral
  url: rules/powerhq-rules.yml
- group: start
  href: https://artifacts.apis.io/powerhq/sandbox/powerhq-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/powerhq-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/powerhq/authentication/powerhq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/powerhq-authentication.yml
- group: design
  href: https://artifacts.apis.io/powerhq/errors/powerhq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/powerhq-problem-types.yml
- group: design
  href: https://artifacts.apis.io/powerhq/conformance/powerhq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/powerhq-conformance.yml
- group: agent
  href: https://artifacts.apis.io/powerhq/llms/powerhq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/powerhq-llms.txt
- group: other
  href: https://artifacts.apis.io/powerhq/a2a/powerhq-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/powerhq-a2a.yml
- group: agent
  href: https://artifacts.apis.io/powerhq/well-known/powerhq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/powerhq-well-known.yml
- group: other
  href: https://artifacts.apis.io/powerhq/hosts/powerhq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/powerhq-hosts.yml
- group: other
  href: https://artifacts.apis.io/powerhq/vendors/powerhq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/powerhq-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.powerhq.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.powerhq.co/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.powerhq.co/concepts/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://docs.powerhq.co/reference/types
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.powerhq.co/quickstart
- group: auth
  href: https://artifacts.apis.io/powerhq/security/powerhq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/powerhq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.powerhq.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.powerhq.co
- group: commercial
  href: https://artifacts.apis.io/powerhq/terms/powerhq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/powerhq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/powerhq/privacy/powerhq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/powerhq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/powerhq/eligibility/powerhq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/powerhq-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/powerhq/ai-preferences/powerhq-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/powerhq-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/powerhq/data-license/powerhq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/powerhq-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.powerhq.co/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.powerhq.co/.well-known/skills/index.json
created: '2026-10-02'
description: PowerHQ provides infrastructure for retail electricity commerce, offering a marketplace, drop‑in storefront, and a standardized API that gives access to plan data, real‑time pricing, validation, and enrollment across deregulated markets. It serves energy providers, developers, partners, and brokers who want to list plans, integrate enrollment, or add energy shopping experiences to their sites with minimal IT effort.
layout: provider
modified: '2026-10-02'
name: PowerHQ
nav: Providers
network: true
overview: 'PowerHQ is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy Commerce, Retail Electricity, Marketplace, Energy Providers, and Developers.


  The PowerHQ catalog on APIs.io includes 1 Spectral governance ruleset.


  PowerHQ''s developer surface includes sandbox, authentication, pricing, API reference, getting-started guide, documentation, and 20 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: PowerHQ API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: powerhq-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 13.2
      score: 14.8
      weight: 0.15
    base: 27.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.02
  coverage:
    artifact_dirs: 22
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 52.8
    discoverability: 69.6
    operational_transparency: 0.0
  previous_composite: 28.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/powerhq/powerhq-2026-10-11T112725.png
security:
- kind: authentication
  name: PowerHQ Authentication
  slug: powerhq-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PowerHQ Domain Security
  slug: powerhq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: powerhq
tags:
- Energy Commerce
- Retail Electricity
- Marketplace
- Energy Providers
- Developers
- Partners
website: https://www.powerhq.co
---
