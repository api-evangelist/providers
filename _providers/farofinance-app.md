---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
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
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 3
  name: Faro Agentic Access
  operation_count: 88
  slug: farofinance-app-agentic-access
  summary_line: 88 operations · 51 acting · 3 human-in-the-loop
api_count: 2
apis:
- description: Faro provides a trust API returning verdicts for URLs, payees, and messages.
  name: Faro API
  slug: faro-api
- baseURL: https://api.farofinance.app
  baseurl_source: declared
  description: Mandate-scoped entity watches for `artifact.flagged` webhooks.
  name: Faro Alerts API
  slug: farofinance-app-alerts-api
- baseURL: https://api.farofinance.app
  baseurl_source: declared
  description: 'On-chain Faro credential attestations on Base (EAS SchemaRegistry). The chain publishes the credential, never the verdict: an active, unexpired, unrevoked attestation means the subject held a current '
  name: Faro Attestations API
  slug: farofinance-app-attestations-api
- baseURL: https://api.farofinance.app
  baseurl_source: declared
  description: The Credentials API from Faro, for credentials.
  name: Faro Credentials API
  slug: farofinance-app-credentials-api
- baseURL: https://api.farofinance.app
  baseurl_source: declared
  description: Self-serve visibility for your API key — usage and recent verdicts.
  name: Faro Dashboard API
  slug: farofinance-app-dashboard-api
- baseURL: https://api.farofinance.app
  baseurl_source: declared
  description: Self-serve API-key issuance via an email magic link.
  name: Faro Keys API
  slug: farofinance-app-keys-api
- baseURL: https://api.farofinance.app
  baseurl_source: declared
  description: 'Signed trust receipts + the transparency log: verify offline against `/.well-known/jwks.json`, prove inclusion against the signed day roots at `/.well-known/faro-log-roots` (anchored to Base).'
  name: Faro Receipts API
  slug: farofinance-app-receipts-api
- baseURL: https://api.farofinance.app
  baseurl_source: declared
  description: Report feedback and generate cited diligence reports.
  name: Faro Reports API
  slug: farofinance-app-reports-api
- baseURL: https://api.farofinance.app
  baseurl_source: declared
  description: Faro Pages, Agent Registry, Guard checkout, Keepers, Verified Club, Trust Index, and billing entitlements — surfaces over the same engine.
  name: Faro Suite API
  slug: farofinance-app-suite-api
- baseURL: https://api.farofinance.app
  baseurl_source: declared
  description: Health and liveness.
  name: Faro System API
  slug: farofinance-app-system-api
- baseURL: https://api.farofinance.app
  baseurl_source: declared
  description: Get a verdict for a URL, payee, or message — the core of the API.
  name: Faro Verify API
  slug: farofinance-app-verify-api
- baseURL: https://api.farofinance.app
  baseurl_source: declared
  description: Register endpoints to receive signed `artifact.flagged` events.
  name: Faro Webhooks API
  slug: farofinance-app-webhooks-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/farofinance-app/capabilities/farofinance-app-capability-edges.yml
  title: Faro Business Capability Map
  type: CapabilityMap
  url: capabilities/farofinance-app-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/farofinance-app/rules/farofinance-app-rules.yml
  title: ''
  type: Spectral
  url: rules/farofinance-app-rules.yml
- group: design
  href: https://artifacts.apis.io/farofinance-app/json-ld/farofinance-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/farofinance-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/farofinance-app/vocabulary/farofinance-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/farofinance-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/farofinance-app/conformance/farofinance-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/farofinance-app-conformance.yml
- group: other
  href: https://artifacts.apis.io/farofinance-app/vendors/farofinance-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/farofinance-app-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/farofinance-app/plans/farofinance-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/farofinance-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/farofinance-app/data-model/farofinance-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/farofinance-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/farofinance-app/changelog/farofinance-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/farofinance-app-changelog.yml
- group: auth
  href: https://artifacts.apis.io/farofinance-app/authentication/farofinance-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/farofinance-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/farofinance-app/errors/farofinance-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/farofinance-app-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/farofinance-app/mcp/farofinance-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/farofinance-app-mcp.yml
- group: other
  href: https://artifacts.apis.io/farofinance-app/hosts/farofinance-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/farofinance-app-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.farofinance.app/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.farofinance.app/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.farofinance.app/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.farofinance.app/docs/mcp
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.farofinance.app/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.farofinance.app/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://www.farofinance.app/docs/api-reference
- group: auth
  href: https://artifacts.apis.io/farofinance-app/security/farofinance-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farofinance-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://farofinance.app/
created: '2026-11-08'
description: Faro provides an API that tells your app or agent whether a link, payee, or message is safe before anyone acts on it — one call, one plain-language verdict. The service focuses on security, fraud detection, and verification for payments and communications.
json_schemas:
- name: AttestationOut
  property_count: 19
  slug: farofinance-app-attestation-out
- name: EasSchemaOut
  property_count: 18
  slug: farofinance-app-eas-schema-out
- name: PaymentIntentIn
  property_count: 7
  slug: farofinance-app-payment-intent-in
- name: ReceiptOut
  property_count: 12
  slug: farofinance-app-receipt-out
- name: VerdictResult
  property_count: 11
  slug: farofinance-app-verdict-result
- name: VerifyBeforePayIn
  property_count: 3
  slug: farofinance-app-verify-before-pay-in
jsonld:
- class_count: 65
  name: Farofinance App Context
  property_count: 162
  slug: farofinance-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.farofinance.app requiring an API key; 6 tools listed.
  name: Faro MCP Server
  slug: farofinance-app-mcp-yml
modified: '2026-11-08'
name: Faro
nav: Providers
network: true
overview: 'Faro publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Alerts API, Attestations API, Credentials API, and 9 more. Tagged areas include Company, Security, Fraud Prevention, Verification, and Payments.


  The Faro catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Faro''s developer surface includes changelog, authentication, signup flow, pricing, documentation, getting-started guide, API reference, and 15 more developer resources.'
plans:
- name: Faro Plans Pricing
  plan_count: 5
  slug: farofinance-app-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Faro API Rules
  rule_count: 60
  severity_counts:
    error: 50
    hint: 0
    info: 4
    warn: 6
  slug: farofinance-app-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 19.5
      score: 13.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 46.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.06
  coverage:
    artifact_dirs: 23
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 39.5
    discoverability: 65.0
    operational_transparency: 14.3
  previous_composite: 47.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Faro Authentication
  slug: farofinance-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Faro Domain Security
  slug: farofinance-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 5
skills:
- name: farofinance-app-dashboard-view
  slug: farofinance-app-dashboard-view
  url: https://artifacts.apis.io/farofinance-app/skills/farofinance-app-dashboard-view.md
- name: farofinance-app-manage-alert-watches
  slug: farofinance-app-manage-alert-watches
  url: https://artifacts.apis.io/farofinance-app/skills/farofinance-app-manage-alert-watches.md
- name: farofinance-app-manage-webhooks
  slug: farofinance-app-manage-webhooks
  url: https://artifacts.apis.io/farofinance-app/skills/farofinance-app-manage-webhooks.md
- name: farofinance-app-publish-page
  slug: farofinance-app-publish-page
  url: https://artifacts.apis.io/farofinance-app/skills/farofinance-app-publish-page.md
- name: farofinance-app-verify-batch
  slug: farofinance-app-verify-batch
  url: https://artifacts.apis.io/farofinance-app/skills/farofinance-app-verify-batch.md
slug: farofinance-app
tags:
- Company
- Security
- Fraud Prevention
- Verification
- Payments
website: https://farofinance.app/
---
