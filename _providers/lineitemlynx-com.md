---
access_model:
  confidence: high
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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: LineItemLynx Agentic Access
  operation_count: 11
  slug: lineitemlynx-com-agentic-access
  summary_line: 11 operations · 6 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://lineitemlynx-aws-api.rayght555.workers.dev
  baseurl_source: declared
  description: The Aws API from LineItemLynx, for aws.
  name: LineItemLynx Aws API
  slug: lineitemlynx-com-aws-api
- baseURL: https://commerce.lineitemlynx.com
  baseurl_source: declared
  description: The Balance API from LineItemLynx, for balance.
  name: LineItemLynx Balance API
  slug: lineitemlynx-com-balance-api
- baseURL: https://commerce.lineitemlynx.com
  baseurl_source: declared
  description: The Checkout API from LineItemLynx, for checkout.
  name: LineItemLynx Checkout API
  slug: lineitemlynx-com-checkout-api
- baseURL: https://commerce.lineitemlynx.com
  baseurl_source: declared
  description: The Register API from LineItemLynx, for register.
  name: LineItemLynx Register API
  slug: lineitemlynx-com-register-api
- baseURL: https://api.lineitemlynx.com
  baseurl_source: declared
  description: The Usage API from LineItemLynx, for usage.
  name: LineItemLynx Usage API
  slug: lineitemlynx-com-usage-api
- baseURL: https://lineitemlynx-aws-api.rayght555.workers.dev
  baseurl_source: declared
  description: The .well Known API from LineItemLynx, for .well known.
  name: LineItemLynx .well Known API
  slug: lineitemlynx-com-well-known-api
- baseURL: https://api.lineitemlynx.com
  baseurl_source: declared
  description: The Health API from LineItemLynx, for health.
  name: LineItemLynx Health API
  slug: lineitemlynx-com-health-api
- baseURL: https://api.lineitemlynx.com
  baseurl_source: declared
  description: The Verify API from LineItemLynx, for verify.
  name: LineItemLynx Verify API
  slug: lineitemlynx-com-verify-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/lineitemlynx-com/overlays/lineitemlynx-com-aws-marketplace-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lineitemlynx-com-aws-marketplace-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/lineitemlynx-com/integrations/lineitemlynx-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lineitemlynx-com-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/lineitemlynx-com/packages/lineitemlynx-com-packages.yml
  title: ''
  type: SDKs
  url: packages/lineitemlynx-com-packages.yml
- group: build
  href: https://artifacts.apis.io/lineitemlynx-com/packages/lineitemlynx-com-packages.yml
  title: ''
  type: Packages
  url: packages/lineitemlynx-com-packages.yml
- group: agent
  href: https://artifacts.apis.io/lineitemlynx-com/agentic-access/lineitemlynx-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lineitemlynx-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lineitemlynx-com/plans/lineitemlynx-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lineitemlynx-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lineitemlynx-com/rules/lineitemlynx-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lineitemlynx-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lineitemlynx-com/vocabulary/lineitemlynx-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lineitemlynx-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lineitemlynx-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/lineitemlynx-com/cli/lineitemlynx-com-cli.yml
  title: ''
  type: CLI
  url: cli/lineitemlynx-com-cli.yml
- group: start
  href: https://artifacts.apis.io/lineitemlynx-com/sandbox/lineitemlynx-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lineitemlynx-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/lineitemlynx-com/lifecycle/lineitemlynx-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lineitemlynx-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lineitemlynx-com/conventions/lineitemlynx-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lineitemlynx-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/lineitemlynx-com/conventions/lineitemlynx-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lineitemlynx-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lineitemlynx-com/authentication/lineitemlynx-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lineitemlynx-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/lineitemlynx-com/errors/lineitemlynx-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lineitemlynx-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lineitemlynx-com/conformance/lineitemlynx-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lineitemlynx-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lineitemlynx-com/llms/lineitemlynx-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lineitemlynx-com-llms.txt
- group: other
  href: https://artifacts.apis.io/lineitemlynx-com/hosts/lineitemlynx-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lineitemlynx-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lineitemlynx-com/vendors/lineitemlynx-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lineitemlynx-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lineitemlynx-com/security/lineitemlynx-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lineitemlynx-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lineitemlynx.com
- group: operate
  title: ''
  type: Support
  url: mailto:remy@lineitemlynx.com
- group: commercial
  title: ''
  type: Pricing
  url: https://lineitemlynx.com/#pricing
- group: docs
  title: ''
  type: Documentation
  url: https://lineitemlynx.com/commercial-guide.md
- group: docs
  title: ''
  type: APIReference
  url: https://lineitemlynx.com/commercial-openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://lineitemlynx.com/commercial-guide.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lineitemlynx.com/commercial-policy.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lineitemlynx.com/commercial-policy.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://lineitemlynx.com/commercial-policy.html
created: '2026-12-12'
description: LineItemLynx checks structured USD purchase orders against caller-supplied SKU prices, units, quantity limits and order history before approval or ERP entry, returning the lines that need review with the expected price and dollar difference. US businesses can register a key for free and buy 100 verifications for $10 through Stripe Checkout at commerce.lineitemlynx.com. Each purchase needs buyer authorization and there is no automatic recharge. A separate AWS Marketplace x402 flow is documented at a proposed $0.10 per verification; the published AWS contract lists that endpoint as locked pending release. api.lineitemlynx.com is a synthetic sandbox.
layout: provider
modified: '2026-12-24'
name: LineItemLynx
nav: Providers
network: true
overview: 'LineItemLynx publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Aws API, Balance API, Checkout API, and 5 more. Tagged areas include Purchase Order Verification, Purchase Orders, Procurement, Accounts Payable, and Verification.


  The LineItemLynx catalog on APIs.io includes 1 Spectral governance ruleset.


  LineItemLynx''s developer surface includes CLI, sandbox, authentication, support, pricing, documentation, API reference, and 23 more developer resources.'
plans:
- name: LineItemLynx Plans Pricing
  plan_count: 1
  slug: lineitemlynx-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: LineItemLynx Rate Limits
  slug: lineitemlynx-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: LineItemLynx API Rules
  rule_count: 42
  severity_counts:
    error: 37
    hint: 0
    info: 4
    warn: 1
  slug: lineitemlynx-com-rules
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.99
  coverage:
    artifact_dirs: 25
    catalog_earned: 51.8
    catalog_earned_first_party: 8.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 18.1
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 56.4
    developer_ergonomics: 69.2
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 62.5
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: LineItemLynx Authentication
  slug: lineitemlynx-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: LineItemLynx Domain Security
  slug: lineitemlynx-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: lineitemlynx-fund-account-with-approval
  slug: lineitemlynx-com-fund-account-with-approval
  url: https://artifacts.apis.io/lineitemlynx-com/skills/lineitemlynx-com-fund-account-with-approval.md
- name: lineitemlynx-verify-purchase-order
  slug: lineitemlynx-com-verify-purchase-order
  url: https://artifacts.apis.io/lineitemlynx-com/skills/lineitemlynx-com-verify-purchase-order.md
slug: lineitemlynx-com
tags:
- Purchase Order Verification
- Purchase Orders
- Procurement
- Accounts Payable
- Verification
- AWS Marketplace
website: https://lineitemlynx.com
---
