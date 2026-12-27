---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.plcs.ai/api/v1
  baseurl_source: declared
  description: 'PLCs.ai API as documented publicly: 17 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: PLCs.ai API
  slug: plcs-ai-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/plcs-ai/capabilities/plcs-ai-capability-edges.yml
  title: PLCs.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/plcs-ai-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/plcs-ai/rate-limits/plcs-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/plcs-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/plcs-ai/plans/plcs-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plcs-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/plcs-ai/rules/plcs-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/plcs-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/plcs-ai/json-ld/plcs-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/plcs-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/plcs-ai/vocabulary/plcs-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plcs-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/plcs-ai/data-model/plcs-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plcs-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/plcs-ai/conventions/plcs-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/plcs-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/plcs-ai/conventions/plcs-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plcs-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.plcs.ai/data
- group: auth
  href: https://artifacts.apis.io/plcs-ai/security/plcs-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/plcs-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/plcs-ai/authentication/plcs-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plcs-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/plcs-ai/conformance/plcs-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plcs-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/plcs-ai/llms/plcs-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plcs-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/plcs-ai/well-known/plcs-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plcs-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/plcs-ai/hosts/plcs-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plcs-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/plcs-ai/vendors/plcs-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/plcs-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/plcs-ai/packages/plcs-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/plcs-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/plcs-ai/packages/plcs-ai-packages.yml
  title: ''
  type: Packages
  url: packages/plcs-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.plcs.ai/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.plcs.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.plcs.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.plcs.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.plcs.ai/auth/signin
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.plcs.ai
- group: company
  title: ''
  type: Blog
  url: https://www.plcs.ai/blog
- group: docs
  title: ''
  type: APIReference
  url: https://developer.plcs.ai/developer/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.plcs.ai/developer/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developer.plcs.ai/
- group: auth
  href: https://artifacts.apis.io/plcs-ai/security/plcs-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/plcs-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/plcs-ai/security/plcs-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/plcs-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/plcs-ai/security/plcs-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plcs-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plcs.ai/
coverage:
  checked: '2026-11-21'
  detail: Developer reference page is a JavaScript‑rendered site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://developer.plcs.ai/developer/reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: PLCs.ai provides an AI‑powered platform that translates complex PLC code into plain English, offers instant troubleshooting, code generation, and full‑context documentation for industrial automation. Targeting engineers working with Siemens TIA Portal, Rockwell Studio 5000, CODESYS V3 and other vendors, the service isolates customer data, never uses it to train AI, and encrypts data at rest and in transit. It aims to preserve institutional knowledge, reduce reliance on single experts, and accelerate plant operations through automated analysis and safe code changes.
image: https://www.plcs.ai/opengraph-image?8d9fc920a20ec035
json_schemas:
- name: GetExportsExportidResponse
  property_count: 3
  slug: plcs-ai-get-exports-exportid-response
- name: GetProjectsIdHmiValuesResponse
  property_count: 4
  slug: plcs-ai-get-projects-id-hmi-values-response
- name: GetProjectsIdHmiWindowsWindowidResponse
  property_count: 6
  slug: plcs-ai-get-projects-id-hmi-windows-windowid-response
- name: PostConversationsCidMessagesResponse
  property_count: 4
  slug: plcs-ai-post-conversations-cid-messages-response
- name: PostProjectsIdGenerateRequest
  property_count: 7
  slug: plcs-ai-post-projects-id-generate-request
- name: PostProjectsIdInterpretRequest
  property_count: 4
  slug: plcs-ai-post-projects-id-interpret-request
jsonld:
- class_count: 12
  name: Plcs Ai Context
  property_count: 24
  slug: plcs-ai-context
layout: provider
modified: '2026-11-21'
name: PLCs.ai
nav: Providers
network: true
overview: 'PLCs.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Industrial Automation, PLC, Documentation, and Troubleshooting.


  The PLCs.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PLCs.ai''s developer surface includes authentication, pricing, engineering blog, API reference, getting-started guide, documentation, and 27 more developer resources.'
plans:
- name: PLCs.ai Plans Pricing
  plan_count: 3
  slug: plcs-ai-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: PLCs.ai Rate Limits
  slug: plcs-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: PLCs.ai API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 2
  slug: plcs-ai-rules
score:
  band: developing
  composite: 53.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.17
      facet: regulatory
      mean: 15.1
      score: 36.2
      weight: 0.15
    base: 50.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.68
  coverage:
    artifact_dirs: 24
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PLCs.ai Authentication
  slug: plcs-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PLCs.ai Domain Security
  slug: plcs-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: PLCs.ai Vulnerability Disclosure
  slug: plcs-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: PLCs.ai Trust Center
  slug: plcs-ai-trust-center
  summary_line: SOC 2, GDPR
slug: plcs-ai
tags:
- Artificial Intelligence
- Industrial Automation
- PLC
- Documentation
- Troubleshooting
website: https://plcs.ai/
---
