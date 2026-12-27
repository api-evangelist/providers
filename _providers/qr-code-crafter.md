---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: QR Code Crafter Agentic Access
  operation_count: 19
  slug: qr-code-crafter-agentic-access
  summary_line: 19 operations · 13 acting
api_count: 1
apis:
- baseURL: https://qrcodecrafter.com
  baseurl_source: spec
  description: The Dynamic Qr API from QR Code Crafter — 2 operation(s) for dynamic qr.
  name: QR Code Crafter Dynamic Qr API
  slug: qr-code-crafter-dynamic-qr-api
- baseURL: https://qrcodecrafter.com
  baseurl_source: spec
  description: The Dynamic Qr Vaults API from QR Code Crafter — 5 operation(s) for dynamic qr vaults.
  name: QR Code Crafter Dynamic Qr Vaults API
  slug: qr-code-crafter-dynamic-qr-vaults-api
- baseURL: https://qrcodecrafter.com
  baseurl_source: spec
  description: The .netlify API from QR Code Crafter — 3 operation(s) for .netlify.
  name: QR Code Crafter .netlify API
  slug: qr-code-crafter-netlify-api
- baseURL: https://qrcodecrafter.com
  baseurl_source: spec
  description: The R API from QR Code Crafter — 1 operation(s) for r.
  name: QR Code Crafter R API
  slug: qr-code-crafter-r-api
- baseURL: https://qrcodecrafter.com
  baseurl_source: spec
  description: The Send Feedback API from QR Code Crafter — 1 operation(s) for send feedback.
  name: QR Code Crafter Send Feedback API
  slug: qr-code-crafter-send-feedback-api
artifact_total: 17
collections:
- collection_type: open
  name: QRCodeCrafter API
  slug: open-qr-code-crafter-openapi-original
common:
- group: other
  href: https://artifacts.apis.io/qr-code-crafter/overlays/qr-code-crafter-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/qr-code-crafter-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://qrcodecrafter.com
- group: docs
  title: ''
  type: Documentation
  url: https://qrcodecrafter.com/qr-code-api
- group: docs
  title: ''
  type: APIReference
  url: https://qrcodecrafter.com/openapi.yaml
- group: commercial
  title: ''
  type: Pricing
  url: https://qrcodecrafter.com/qr-code-api-pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qrcodecrafter.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qrcodecrafter.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@qrcodecrafter.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://qrcodecrafter.com/faq
- group: agent
  title: ''
  type: LLMsTxt
  url: https://qrcodecrafter.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/qr-code-crafter/llms/qr-code-crafter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qr-code-crafter-llms.txt
- group: agent
  href: https://artifacts.apis.io/qr-code-crafter/mcp/qr-code-crafter-mcp.yml
  title: ''
  type: WebMCP
  url: mcp/qr-code-crafter-mcp.yml
- group: agent
  href: https://artifacts.apis.io/qr-code-crafter/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/qr-code-crafter/agentic-access/qr-code-crafter-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qr-code-crafter-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/qr-code-crafter/well-known/qr-code-crafter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qr-code-crafter-well-known.yml
- group: auth
  href: https://artifacts.apis.io/qr-code-crafter/authentication/qr-code-crafter-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qr-code-crafter-authentication.yml
- group: design
  href: https://artifacts.apis.io/qr-code-crafter/conventions/qr-code-crafter-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qr-code-crafter-conventions.yml
- group: design
  href: https://artifacts.apis.io/qr-code-crafter/conventions/qr-code-crafter-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/qr-code-crafter-conventions.yml
- group: design
  href: https://artifacts.apis.io/qr-code-crafter/errors/qr-code-crafter-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qr-code-crafter-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/qr-code-crafter/rate-limits/qr-code-crafter-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qr-code-crafter-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/qr-code-crafter/plans/qr-code-crafter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qr-code-crafter-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/qr-code-crafter/lifecycle/qr-code-crafter-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qr-code-crafter-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/qr-code-crafter/changelog/qr-code-crafter-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/qr-code-crafter-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://qrcodecrafter.com/feeds/agent-updates.xml
- group: design
  href: https://artifacts.apis.io/qr-code-crafter/conformance/qr-code-crafter-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qr-code-crafter-conformance.yml
- group: build
  href: https://artifacts.apis.io/qr-code-crafter/examples/qr-code-crafter-agent-recipes.yml
  title: ''
  type: Examples
  url: examples/qr-code-crafter-agent-recipes.yml
- group: start
  href: https://artifacts.apis.io/qr-code-crafter/sandbox/qr-code-crafter-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/qr-code-crafter-sandbox.yml
- group: build
  href: https://artifacts.apis.io/qr-code-crafter/packages/qr-code-crafter-packages.yml
  title: ''
  type: Packages
  url: packages/qr-code-crafter-packages.yml
- group: auth
  href: https://artifacts.apis.io/qr-code-crafter/security/qr-code-crafter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qr-code-crafter-domain-security.yml
- group: other
  title: ''
  type: APIsJSON
  url: https://qrcodecrafter.com/apis.json
- group: commercial
  href: https://artifacts.apis.io/qr-code-crafter/terms/qr-code-crafter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qr-code-crafter-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qr-code-crafter/privacy/qr-code-crafter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qr-code-crafter-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qr-code-crafter/eligibility/qr-code-crafter-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qr-code-crafter-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/qr-code-crafter/ai-preferences/qr-code-crafter-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/qr-code-crafter-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/qr-code-crafter/data-license/qr-code-crafter-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/qr-code-crafter-data-license.yml
created: '2026-07-24'
description: 'Public QR code generation API by Brand Aspect Ltd (England & Wales, company 05105266) supporting 27 payload types — URL, GS1 Digital Link, Wi-Fi, vCard, event, location, crypto and fifteen payment schemes including PIX, UPI, PromptPay, VietQR, Swiss QR-bill and SEPA/GiroCode — exported as SVG, PNG, JPG, WebP, PDF or EPS at up to 4096px. Adds bounded bulk ZIP generation (50 rows with a manifest), a generate-and-verify endpoint that decodes the finished asset and returns an evidence receipt, and capability-managed dynamic URL redirects and vaults with privacy-preserving aggregate counts and no accounts or visitor tracking. Unusually agent-native for its size: it self-publishes an APIs.json index, OpenAPI 3.0.1 in both JSON and YAML, an ai-plugin manifest, a WebMCP browser-agent context with eight tool schemas, llms.txt, ai.txt, an Atom change feed for agents, and Markdown variants of every public page.'
finops:
- has_sources: true
  method: derived
  name: QR Code Crafter Finops
  primary_unit: ''
  service_category: ''
  slug: qr-code-crafter-finops
  template: true
image: https://qrcodecrafter.com/icons/icon-512x512.png
layout: provider
modified: '2026-08-11'
name: QR Code Crafter
nav: Providers
network: true
overview: 'QR Code Crafter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Dynamic Qr API, Dynamic Qr Vaults API, .netlify API, and 2 more. Tagged areas include QR Codes, QR Code Generation, Static Qr, Dynamic QR, and dynamic redirects.


  The QR Code Crafter catalog on APIs.io includes 1 Spectral governance ruleset.


  QR Code Crafter''s developer surface includes documentation, API reference, pricing, support, authentication, changelog, code examples, and 28 more developer resources.'
plans:
- name: QR Code Crafter Plans Pricing
  plan_count: 1
  slug: qr-code-crafter-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 4
  name: QR Code Crafter Rate Limits
  slug: qr-code-crafter-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: QR Code Crafter API Rules
  rule_count: 62
  severity_counts:
    error: 52
    hint: 0
    info: 5
    warn: 5
  slug: qr-code-crafter-rules
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.86
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 20.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 66.1
    developer_ergonomics: 41.3
    discoverability: 70.0
    operational_transparency: 42.9
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/qr-code-crafter/qr-code-crafter-2026-08-17T081420.png
security:
- kind: authentication
  name: QR Code Crafter Authentication
  slug: qr-code-crafter-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: QR Code Crafter Domain Security
  slug: qr-code-crafter-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: Bulk generation and capability-managed vaults
  slug: qr-code-crafter-bulk-and-vaults
  url: https://artifacts.apis.io/qr-code-crafter/skills/qr-code-crafter-bulk-and-vaults.md
- name: Generate and verify a production QR candidate
  slug: qr-code-crafter-generate-and-verify
  url: https://artifacts.apis.io/qr-code-crafter/skills/qr-code-crafter-generate-and-verify.md
- name: Generate a static QR code asset
  slug: qr-code-crafter-generate-static-qr
  url: https://artifacts.apis.io/qr-code-crafter/skills/qr-code-crafter-generate-static-qr.md
- name: Create and manage a dynamic QR redirect
  slug: qr-code-crafter-manage-dynamic-qr
  url: https://artifacts.apis.io/qr-code-crafter/skills/qr-code-crafter-manage-dynamic-qr.md
slug: qr-code-crafter
tags:
- QR Codes
- QR Code Generation
- Static Qr
- Dynamic QR
- dynamic redirects
- image export
- bulk generation
- Developer Tools
- OpenAPI
- WebMCP
- Browser Agents
- payments (QR)
- Agent Readiness
- llms.txt
- capability tokens
website: https://qrcodecrafter.com
---
