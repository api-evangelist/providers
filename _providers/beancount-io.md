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
  band_gated_from: agent-native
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Beancount.io Agentic Access
  operation_count: 6
  slug: beancount-io-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL: https://beancount.io
  baseurl_source: declared
  description: Ledger file and BQL operations
  name: Beancount.io Ledger API
  slug: beancount-io-ledger-api
- baseURL: https://beancount.io
  baseurl_source: declared
  description: Model Context Protocol - tool calling for ledgers
  name: Beancount.io MCP API
  slug: beancount-io-mcp-api
- baseURL: https://beancount.io
  baseurl_source: declared
  description: Beancount.io GraphQL API - blog, docs, and ledger queries
  name: Beancount.io Graph QL API
  slug: beancount-io-graph-ql-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/beancount-io/capabilities/beancount-io-capability-edges.yml
  title: Beancount.io Business Capability Map
  type: CapabilityMap
  url: capabilities/beancount-io-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beancount.io/terms-of-service
- group: agent
  href: https://artifacts.apis.io/beancount-io/agentic-access/beancount-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/beancount-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/beancount-io/plans/beancount-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beancount-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/beancount-io/rules/beancount-io-rules.yml
  title: ''
  type: Spectral
  url: rules/beancount-io-rules.yml
- group: design
  href: https://artifacts.apis.io/beancount-io/json-ld/beancount-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/beancount-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/beancount-io/vocabulary/beancount-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/beancount-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/beancount-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/beancount-io/data-model/beancount-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/beancount-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/beancount-io/changelog/beancount-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/beancount-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/beancount-io/errors/beancount-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/beancount-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/beancount-io/conformance/beancount-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beancount-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/beancount-io/llms/beancount-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beancount-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/beancount-io/well-known/beancount-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/beancount-io-security.txt
- group: agent
  href: https://artifacts.apis.io/beancount-io/well-known/beancount-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beancount-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/beancount-io/hosts/beancount-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beancount-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/beancount-io/vendors/beancount-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beancount-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/beancount-io/packages/beancount-io-packages.yml
  title: ''
  type: SDKs
  url: packages/beancount-io-packages.yml
- group: build
  href: https://artifacts.apis.io/beancount-io/packages/beancount-io-packages.yml
  title: ''
  type: Packages
  url: packages/beancount-io-packages.yml
- group: start
  href: https://beancount.io/sign-up/?next=%2Fledger%2F
  title: ''
  type: SignUp
  url: https://beancount.io/sign-up/?next=%2Fledger%2F&utm_source=beancount.io&utm_medium=cta&utm_campaign=nav_signup
- group: auth
  title: ''
  type: Security
  url: https://beancount.io/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://beancount.io/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.v3.beancount.io</code
- group: auth
  href: https://artifacts.apis.io/beancount-io/scopes/beancount-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/beancount-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/beancount-io/authentication/beancount-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beancount-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/beancount-io/security/beancount-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/beancount-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/beancount-io/security/beancount-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beancount-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beancount.io/
- group: docs
  title: ''
  type: Documentation
  url: https://beancount.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://beancount.io/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://beancount.io/docs/introduction-to-beancount
- group: commercial
  title: ''
  type: Pricing
  url: https://beancount.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beancount.io/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://beancount.io/blog
- group: commercial
  href: https://artifacts.apis.io/beancount-io/terms/beancount-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beancount-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beancount-io/privacy/beancount-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beancount-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beancount-io/eligibility/beancount-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beancount-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beancount-io/ai-preferences/beancount-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beancount-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/beancount-io/data-license/beancount-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beancount-io-data-license.yml
created: '2026-11-02'
description: Beancount.io provides hosted plain‑text accounting powered by Git and AI. It offers bookkeeping, bank sync, smart import of statements, AI‑driven insights, and customizable reporting. Designed for couples, freelancers, professionals, and small businesses, the platform delivers an auditable, version‑controlled ledger with collaborative features and open‑source tooling.
finops:
- has_sources: true
  method: derived
  name: Beancount.io Finops
  primary_unit: ''
  service_category: ''
  slug: beancount-io-finops
  template: true
image: https://opengraph-image.blockeden.xyz/og/beancount-io/v1/card.webp?title=Beancount.io%20%E2%80%94%20Hosted%20Plain-Text%20Accounting%20with%20Git%20%26%20AI
json_schemas:
- name: Error
  property_count: 4
  slug: beancount-io-error
- name: MCPManifest
  property_count: 5
  slug: beancount-io-mcpmanifest
jsonld:
- class_count: 3
  name: Beancount Io Context
  property_count: 10
  slug: beancount-io-context
layout: provider
modified: '2026-11-02'
name: Beancount.io
nav: Providers
network: true
overview: 'Beancount.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Ledger API, MCP API, and Graph QL API. Tagged areas include Accounting, Finance, Software-as-a-Service, Open Source, and Collaboration.


  The Beancount.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Beancount.io''s developer surface includes changelog, signup flow, authentication, documentation, API reference, getting-started guide, pricing, and 32 more developer resources.'
plans:
- name: Beancount.io Plans Pricing
  plan_count: 5
  slug: beancount-io-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Beancount.io API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: beancount-io-rules
scopes:
- name: Beancount.io Scopes
  scope_count: 3
  slug: beancount-io-scopes
  summary_line: 3 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 61.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.22
  coverage:
    artifact_dirs: 39
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 70.7
    developer_ergonomics: 55.2
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/beancount-io/beancount-io-2026-12-08T193848.png
security:
- kind: authentication
  name: Beancount.io Authentication
  slug: beancount-io-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Beancount.io Domain Security
  slug: beancount-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Beancount.io Vulnerability Disclosure
  slug: beancount-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: beancount-io-graphql-query
  slug: beancount-io-graphql-query
  url: https://artifacts.apis.io/beancount-io/skills/beancount-io-graphql-query.md
- name: beancount-io-mcp-invoke
  slug: beancount-io-mcp-invoke
  url: https://artifacts.apis.io/beancount-io/skills/beancount-io-mcp-invoke.md
slug: beancount-io
tags:
- Accounting
- Finance
- Software-as-a-Service
- Open Source
- Collaboration
website: https://beancount.io/
---
