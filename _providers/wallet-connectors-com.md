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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Wallet Connectors Agentic Access
  operation_count: 16
  slug: wallet-connectors-com-agentic-access
  summary_line: 16 operations · 6 acting
api_count: 1
apis:
- baseURL: https://login.openid4vc-hub.com
  baseurl_source: declared
  description: Discovery, mandatory PKCE S256, signed ID Tokens and UserInfo.
  name: Wallet Connectors OIDC Bridge API
  slug: wallet-connectors-com-oidc-bridge-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/wallet-connectors-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/wallet-connectors-com/agentic-access/wallet-connectors-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wallet-connectors-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/wallet-connectors-com/plans/wallet-connectors-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wallet-connectors-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wallet-connectors-com/rules/wallet-connectors-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wallet-connectors-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wallet-connectors-com/json-ld/wallet-connectors-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wallet-connectors-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wallet-connectors-com/vocabulary/wallet-connectors-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wallet-connectors-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wallet-connectors-com/data-model/wallet-connectors-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wallet-connectors-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/wallet-connectors-com/errors/wallet-connectors-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wallet-connectors-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wallet-connectors-com/conformance/wallet-connectors-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wallet-connectors-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/wallet-connectors-com/hosts/wallet-connectors-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wallet-connectors-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://wallet-connectors.com/auth/login
- group: auth
  href: https://artifacts.apis.io/wallet-connectors-com/authentication/wallet-connectors-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wallet-connectors-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wallet-connectors-com/security/wallet-connectors-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wallet-connectors-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wallet-connectors.com/
- group: docs
  title: ''
  type: Documentation
  url: https://wallet-connectors.com/api/docs/guide.html
- group: docs
  title: ''
  type: APIReference
  url: https://wallet-connectors.com/api/docs/bridge.html
- group: commercial
  title: ''
  type: Pricing
  url: https://wallet-connectors.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wallet-connectors.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wallet-connectors.com/privacy/
created: '2026-11-28'
description: Wallet Connectors provides open-source plugins and integrations enabling EUDI wallet sign‑in and age verification across WordPress, Moodle, Keycloak, Shopify, Wix and other platforms. It offers an MCP connector for AI agents, allowing developers to embed wallet authentication into applications. The service is free, hosted at wallet-connectors.com, and backed by the Web3 Digital Wallet organization.
image: https://wallet-connectors.com/static/img/connectors-social-en.png
json_schemas:
- name: UserInfo
  property_count: 14
  slug: wallet-connectors-com-user-info
jsonld:
- class_count: 1
  name: Wallet Connectors Com Context
  property_count: 14
  slug: wallet-connectors-com-context
layout: provider
modified: '2026-11-28'
name: Wallet Connectors
nav: Providers
network: true
overview: 'Wallet Connectors publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: OIDC Bridge API. Tagged areas include Company, Identity, Wallets, Integration, and OpenID.


  The Wallet Connectors catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wallet Connectors'' developer surface includes authentication, documentation, API reference, pricing, and 15 more developer resources.'
plans:
- name: Wallet Connectors Plans Pricing
  plan_count: 3
  slug: wallet-connectors-com-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Wallet Connectors API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: wallet-connectors-com-rules
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 19.5
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.86
  coverage:
    artifact_dirs: 20
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 62.6
    developer_ergonomics: 34.2
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Wallet Connectors Authentication
  slug: wallet-connectors-com-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Wallet Connectors Domain Security
  slug: wallet-connectors-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: wallet-connectors-com
tags:
- Company
- Identity
- Wallets
- Integration
- OpenID
website: https://wallet-connectors.com/
---
