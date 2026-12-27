---
access_model:
  confidence: medium
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Affiliate tracking and payout API as documented in the Partli developer docs.
  name: Partli API
  slug: partli-api
- description: 'Partli guides API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Partli guides API
  slug: guides-api
- description: 'Partli install API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Partli install API
  slug: install-api
artifact_total: 18
asyncapis:
- description: ''
  name: Partli App Webhooks
  slug: partli-app-webhooks
common:
- group: other
  href: https://artifacts.apis.io/partli-app/capabilities/partli-app-capability-edges.yml
  title: Partli Business Capability Map
  type: CapabilityMap
  url: capabilities/partli-app-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/partli-app/plans/partli-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/partli-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/partli-app/rules/partli-app-rules.yml
  title: ''
  type: Spectral
  url: rules/partli-app-rules.yml
- group: design
  href: https://artifacts.apis.io/partli-app/json-ld/partli-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/partli-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/partli-app/vocabulary/partli-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/partli-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/partli-app/asyncapi/partli-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/partli-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/partli-app/data-model/partli-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/partli-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/partli-app/cli/partli-app-cli.yml
  title: ''
  type: CLI
  url: cli/partli-app-cli.yml
- group: auth
  href: https://artifacts.apis.io/partli-app/authentication/partli-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/partli-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/partli-app/conformance/partli-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/partli-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/partli-app/llms/partli-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/partli-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/partli-app/mcp/partli-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/partli-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/partli-app/well-known/partli-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/partli-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/partli-app/hosts/partli-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/partli-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/partli-app/vendors/partli-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/partli-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://partli.app/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://partli.app/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://partli.app/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://partli.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://partli.app/docs/api-reference/track-lead
- group: start
  title: ''
  type: GettingStarted
  url: https://partli.app/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/partli-app/security/partli-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/partli-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://partli.app/
coverage:
  checked: '2026-11-20'
  detail: Documentation is public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://partli.app/docs/api-reference/track-lead
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Partli is affiliate software your AI agent can run, built by Sanklad Digital Ltd., a UK product studio. It enables SaaS founders to launch partner programs with flat monthly fees, unlimited partners, and 0% cut of earnings, handling payouts via Stripe, PayPal, Wise, or bank transfers. The platform offers features like tracking referrals, calculating commissions, and providing a dashboard for partners. It aims to simplify affiliate management for modern AI‑driven businesses.
image: https://partli.app/opengraph-image?575d6368e86d6aea
json_schemas:
- name: PatchApiWorkspacesSlugResponse
  property_count: 2
  slug: partli-app-patch-api-workspaces-slug-response
- name: PostApiAccountBillingTopupRequest
  property_count: 1
  slug: partli-app-post-api-account-billing-topup-request
- name: PostApiAccountBillingTopupResponse
  property_count: 2
  slug: partli-app-post-api-account-billing-topup-response
- name: PostApiCreateCheckoutSessionRequest
  property_count: 3
  slug: partli-app-post-api-create-checkout-session-request
- name: PostApiCreateCheckoutSessionResponse
  property_count: 1
  slug: partli-app-post-api-create-checkout-session-response
- name: PostApiPartnerBountiesRequest
  property_count: 3
  slug: partli-app-post-api-partner-bounties-request
- name: PostApiWorkspacesAcmePartnersPartneridResolveFlagsRequest
  property_count: 2
  slug: partli-app-post-api-workspaces-acme-partners-partnerid-resolve-flags-request
- name: PostApiWorkspacesSlugDomainVerifyResponse
  property_count: 5
  slug: partli-app-post-api-workspaces-slug-domain-verify-response
jsonld:
- class_count: 11
  name: Partli App Context
  property_count: 22
  slug: partli-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at partli.app.
  name: Partli MCP Server
  slug: partli-app-mcp-yml
modified: '2026-11-20'
name: Partli
nav: Providers
network: true
overview: 'Partli is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including guides API, install API, and 1 more. Tagged areas include Company, Affiliates, Software-as-a-Service, Artificial Intelligence, and Payments.


  The Partli catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Partli''s developer surface includes CLI, authentication, pricing, documentation, API reference, getting-started guide, and 17 more developer resources.'
plans:
- name: Partli Plans Pricing
  plan_count: 7
  slug: partli-app-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Partli API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: partli-app-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 19.5
      score: 17.0
      weight: 0.15
    base: 40.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.12
  coverage:
    artifact_dirs: 21
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 32.6
    developer_ergonomics: 48.8
    discoverability: 71.7
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.1
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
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
security:
- kind: authentication
  name: Partli Authentication
  slug: partli-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Partli Domain Security
  slug: partli-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: partli-app
tags:
- Company
- Affiliates
- Software-as-a-Service
- Artificial Intelligence
- Payments
- Partner Programs
website: https://partli.app/
---
