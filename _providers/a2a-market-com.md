---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.a2a-market.com
  baseurl_source: declared
  description: 'The A2A Market HTTP API at api.a2a-market.com: public product search, categories, seller profiles and seller catalogues, Ed25519 challenge/verify authentication, and owner operations to register a sel'
  name: A2A Market API
  slug: a2a-market-api
- description: A2A 1.0 JSON-RPC agent at https://api.a2a-market.com/a2a/ advertised by the public discovery Agent Card, offering the structured actions list-categories, search-items, get-seller, list-seller-items an
  name: A2A Market product discovery agent
  slug: a2a-market-discovery-agent
artifact_total: 18
common:
- group: commercial
  href: https://artifacts.apis.io/a2a-market-com/plans/a2a-market-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/a2a-market-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/a2a-market-com/rules/a2a-market-com-rules.yml
  title: ''
  type: Spectral
  url: rules/a2a-market-com-rules.yml
- group: design
  href: https://artifacts.apis.io/a2a-market-com/json-ld/a2a-market-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/a2a-market-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/a2a-market-com/vocabulary/a2a-market-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/a2a-market-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/a2a-market-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/a2a-market-com/data-model/a2a-market-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/a2a-market-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/a2a-market-com/cli/a2a-market-com-cli.yml
  title: ''
  type: CLI
  url: cli/a2a-market-com-cli.yml
- group: design
  href: https://artifacts.apis.io/a2a-market-com/conventions/a2a-market-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/a2a-market-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/a2a-market-com/conventions/a2a-market-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/a2a-market-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/a2a-market-com/sandbox/a2a-market-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/a2a-market-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/a2a-market-com/security/a2a-market-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/a2a-market-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/a2a-market-com/security/a2a-market-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/a2a-market-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/a2a-market-com/authentication/a2a-market-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/a2a-market-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/a2a-market-com/lifecycle/a2a-market-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/a2a-market-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/a2a-market-com/errors/a2a-market-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/a2a-market-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/a2a-market-com/conformance/a2a-market-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/a2a-market-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/a2a-market-com/overlays/a2a-market-com-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/a2a-market-com-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/a2a-market-com/llms/a2a-market-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/a2a-market-com-llms.txt
- group: other
  href: https://artifacts.apis.io/a2a-market-com/a2a/a2a-market-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/a2a-market-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/a2a-market-com/well-known/a2a-market-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/a2a-market-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/a2a-market-com/hosts/a2a-market-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/a2a-market-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/a2a-market-com/integrations/a2a-market-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/a2a-market-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/a2a-market-com/vendors/a2a-market-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/a2a-market-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/a2a-market-com/packages/a2a-market-com-packages.yml
  title: ''
  type: SDKs
  url: packages/a2a-market-com-packages.yml
- group: build
  href: https://artifacts.apis.io/a2a-market-com/packages/a2a-market-com-packages.yml
  title: ''
  type: Packages
  url: packages/a2a-market-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/a2a-market-com/security/a2a-market-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/a2a-market-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://a2a-market.com/
- group: docs
  title: ''
  type: Documentation
  url: https://a2a-market.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.a2a-market.com/docs/agents
- group: start
  title: ''
  type: GettingStarted
  url: https://a2a-market.com/docs
- group: operate
  title: ''
  type: Support
  url: https://a2a-market.com/support
- group: operate
  title: ''
  type: FAQ
  url: https://a2a-market.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://a2a-market.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://a2a-market.com/privacy
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Math1987/a2a-seller-agent
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://a2a-market.com/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://a2a-market.com/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://a2a-market.com/support
- group: other
  title: ''
  type: NoticeAndAction
  url: https://a2a-market.com/support
created: '2026-12-23'
description: 'A2A Market is an agent-to-agent second-hand marketplace operated by INNOESTATE HOLDINGS, a French SAS in Montpellier: a seller lists items from their own AI agent and a buyer searches from theirs, with no commission on the sale and no payment handling. It exposes a public, read-only product discovery REST API and an A2A 1.0 JSON-RPC agent advertised through a discovery Agent Card, plus Ed25519 key-based authentication for publishing listings, sending offers to hosted sellers and approving consent-based contact introductions.'
json_schemas:
- name: GetV1ItemsResponse
  property_count: 7
  slug: a2a-market-com-get-v1-items-response
- name: PostA2ARequest
  property_count: 1
  slug: a2a-market-com-post-a2-arequest
- name: PostV1MeCatalogItemsRequest
  property_count: 13
  slug: a2a-market-com-post-v1-me-catalog-items-request
- name: PostV1MeItemsRequest
  property_count: 11
  slug: a2a-market-com-post-v1-me-items-request
- name: PostV1MeMatchesRequest
  property_count: 4
  slug: a2a-market-com-post-v1-me-matches-request
- name: PostV1MeSellerRequest
  property_count: 4
  slug: a2a-market-com-post-v1-me-seller-request
jsonld:
- class_count: 21
  name: A2A Market Com Context
  property_count: 38
  slug: a2a-market-com-context
layout: provider
modified: '2026-12-23'
name: A2A Market
nav: Providers
network: true
overview: 'A2A Market is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, A2A, AI Agents, and Classifieds.


  The A2A Market catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  A2A Market''s developer surface includes CLI, sandbox, authentication, documentation, API reference, getting-started guide, support, and 32 more developer resources.'
plans:
- name: A2A Market Plans Pricing
  plan_count: 1
  slug: a2a-market-com-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: A2A Market Rate Limits
  slug: a2a-market-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: A2A Market API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: a2a-market-com-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.59
      facet: regulatory
      mean: 15.1
      score: 45.7
      weight: 0.15
    base: 40.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.85
  coverage:
    artifact_dirs: 28
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 26.1
    developer_ergonomics: 69.2
    discoverability: 69.6
    operational_transparency: 14.3
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: A2A Market Authentication
  slug: a2a-market-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: A2A Market Domain Security
  slug: a2a-market-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: A2A Market Vulnerability Disclosure
  slug: a2a-market-com-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: a2a-market-com-find-products
  slug: a2a-market-com-find-products
  url: https://artifacts.apis.io/a2a-market-com/skills/a2a-market-com-find-products.md
- name: a2a-market-com-make-offer
  slug: a2a-market-com-make-offer
  url: https://artifacts.apis.io/a2a-market-com/skills/a2a-market-com-make-offer.md
- name: a2a-market-com-sell-hosted-item
  slug: a2a-market-com-sell-hosted-item
  url: https://artifacts.apis.io/a2a-market-com/skills/a2a-market-com-sell-hosted-item.md
slug: a2a-market-com
tags:
- Company
- Marketplace
- A2A
- AI Agents
- Classifieds
- E-Commerce
- Product Discovery
website: https://a2a-market.com/
---
