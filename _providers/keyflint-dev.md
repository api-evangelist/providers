---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 1
  name: KeyFlint Agentic Access
  operation_count: 34
  slug: keyflint-dev-agentic-access
  summary_line: 34 operations · 19 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://licenses.keyflint.dev
  baseurl_source: declared
  description: The Billing API from KeyFlint, for billing.
  name: KeyFlint Billing API
  slug: keyflint-dev-billing-api
- baseURL: https://licenses.keyflint.dev
  baseurl_source: declared
  description: The Health API from KeyFlint, for health.
  name: KeyFlint Health API
  slug: keyflint-dev-health-api
- baseURL: https://licenses.keyflint.dev
  baseurl_source: declared
  description: The Licenses API from KeyFlint, for licenses.
  name: KeyFlint Licenses API
  slug: keyflint-dev-licenses-api
- baseURL: https://licenses.keyflint.dev
  baseurl_source: declared
  description: The Quota API from KeyFlint, for quota.
  name: KeyFlint Quota API
  slug: keyflint-dev-quota-api
- baseURL: https://licenses.keyflint.dev
  baseurl_source: declared
  description: The Telemetry API from KeyFlint, for telemetry.
  name: KeyFlint Telemetry API
  slug: keyflint-dev-telemetry-api
- baseURL: https://licenses.keyflint.dev
  baseurl_source: declared
  description: The Webhooks API from KeyFlint, for webhooks.
  name: KeyFlint Webhooks API
  slug: keyflint-dev-webhooks-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/keyflint-dev/agentic-access/keyflint-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/keyflint-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/keyflint-dev/rules/keyflint-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/keyflint-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/keyflint-dev/json-ld/keyflint-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/keyflint-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/keyflint-dev/vocabulary/keyflint-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/keyflint-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/keyflint-dev/data-model/keyflint-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/keyflint-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/keyflint-dev/conventions/keyflint-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/keyflint-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/keyflint-dev/conventions/keyflint-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/keyflint-dev-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/ArceeDev/keyflint/security/policy
- group: design
  href: https://artifacts.apis.io/keyflint-dev/errors/keyflint-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/keyflint-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/keyflint-dev/conformance/keyflint-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keyflint-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/keyflint-dev/llms/keyflint-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keyflint-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/keyflint-dev/well-known/keyflint-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/keyflint-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/keyflint-dev/well-known/keyflint-dev-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/keyflint-dev-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/keyflint-dev/well-known/keyflint-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keyflint-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/keyflint-dev/hosts/keyflint-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/keyflint-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/keyflint-dev/vendors/keyflint-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/keyflint-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/keyflint-dev/packages/keyflint-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/keyflint-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/keyflint-dev/packages/keyflint-dev-packages.yml
  title: ''
  type: Packages
  url: packages/keyflint-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/keyflint-dev/security/keyflint-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/keyflint-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/keyflint-dev/security/keyflint-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keyflint-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keyflint.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://licenses.keyflint.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.keyflint.dev
- group: start
  title: ''
  type: GettingStarted
  url: https://keyflint.dev/guides/paid-mcp-server.html
- group: operate
  title: ''
  type: Support
  url: https://keyflint.dev/privacy.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://keyflint.dev/privacy.html
created: '2026-12-24'
description: KeyFlint provides offline Ed25519 license issuance and credit metering for MCP servers, CLIs, and APIs. It enables developers to issue signed licenses that clients can verify offline, with atomic credit debiting and refunding on failures. The platform integrates with Stripe and LemonSqueezy for payment, offers SDKs for multiple languages, and includes a self‑hosted gateway. Documentation, pricing, and a portal are available at keyflint.dev, with source code on GitHub.
image: https://keyflint.dev/og.png?v=3
json_schemas:
- name: CheckoutRequest
  property_count: 4
  slug: keyflint-dev-checkout-request
- name: LicenseActivateRequest
  property_count: 4
  slug: keyflint-dev-license-activate-request
- name: LicenseIssueRequest
  property_count: 11
  slug: keyflint-dev-license-issue-request
- name: QuotaDeductRequest
  property_count: 5
  slug: keyflint-dev-quota-deduct-request
- name: QuotaRefundRequest
  property_count: 3
  slug: keyflint-dev-quota-refund-request
- name: WebhookSimulationRequest
  property_count: 4
  slug: keyflint-dev-webhook-simulation-request
jsonld:
- class_count: 19
  name: Keyflint Dev Context
  property_count: 37
  slug: keyflint-dev-context
layout: provider
modified: '2026-12-24'
name: KeyFlint
nav: Providers
network: true
overview: 'KeyFlint publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Billing API, Health API, Licenses API, and 3 more. Tagged areas include Fintech, Licensing, Security, MCP, and Open Source.


  The KeyFlint catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  KeyFlint''s developer surface includes documentation, API reference, getting-started guide, support, and 22 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: KeyFlint API Rules
  rule_count: 44
  severity_counts:
    error: 35
    hint: 0
    info: 5
    warn: 4
  slug: keyflint-dev-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.77
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 55.2
    developer_ergonomics: 39.5
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: KeyFlint Domain Security
  slug: keyflint-dev-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: KeyFlint Vulnerability Disclosure
  slug: keyflint-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: keyflint-dev
tags:
- Fintech
- Licensing
- Security
- MCP
- Open Source
website: https://keyflint.dev/
---
