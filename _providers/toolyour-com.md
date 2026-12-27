---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: ToolYour provides REST endpoints for its AI‑assisted tools as documented in the API reference.
  name: ToolYour REST API
  slug: toolyour-rest-api
- baseURL: https://api.toolyour.com
  baseurl_source: declared
  description: ToolYour API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: ToolYour API
  slug: toolyour-com-api
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/toolyour-com/rate-limits/toolyour-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/toolyour-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/toolyour-com/plans/toolyour-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/toolyour-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/toolyour-com/rules/toolyour-com-rules.yml
  title: ''
  type: Spectral
  url: rules/toolyour-com-rules.yml
- group: design
  href: https://artifacts.apis.io/toolyour-com/json-ld/toolyour-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/toolyour-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/toolyour-com/vocabulary/toolyour-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/toolyour-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/toolyour-com/data-model/toolyour-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/toolyour-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/toolyour-com/conventions/toolyour-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/toolyour-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/toolyour-com/conventions/toolyour-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/toolyour-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/toolyour-com/security/toolyour-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/toolyour-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/toolyour-com/authentication/toolyour-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/toolyour-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/toolyour-com/conformance/toolyour-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toolyour-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/toolyour-com/llms/toolyour-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toolyour-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/toolyour-com/well-known/toolyour-com-toolyour-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/toolyour-com-toolyour-security.txt
- group: auth
  href: https://artifacts.apis.io/toolyour-com/well-known/toolyour-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/toolyour-com-security.txt
- group: agent
  href: https://artifacts.apis.io/toolyour-com/well-known/toolyour-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/toolyour-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/toolyour-com/hosts/toolyour-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toolyour-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/toolyour-com/vendors/toolyour-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/toolyour-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/toolyour-com/packages/toolyour-com-packages.yml
  title: ''
  type: SDKs
  url: packages/toolyour-com-packages.yml
- group: build
  href: https://artifacts.apis.io/toolyour-com/packages/toolyour-com-packages.yml
  title: ''
  type: Packages
  url: packages/toolyour-com-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.toolyour.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.toolyour.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.toolyour.com/privacy-policies
- group: start
  title: ''
  type: GettingStarted
  url: https://www.toolyour.com/developers/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/toolyour-com/security/toolyour-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/toolyour-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/toolyour-com/security/toolyour-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toolyour-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.toolyour.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.toolyour.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.toolyour.com/developers/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.toolyour.com/developers/docs/api-reference
- group: commercial
  title: ''
  type: Pricing
  url: https://www.toolyour.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.toolyour.com/auth/signup
coverage:
  checked: '2026-11-26'
  detail: API reference page is a JavaScript‑rendered SPA with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.toolyour.com/developers/docs/api-reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: ToolYour provides AI‑assisted website and workflow checks, offering SEO, security, ship‑readiness and various utility tools. Users can access a REST API or browser‑based tools with a free credit allowance, integrating with assistants like Cursor, Claude, ChatGPT, and Codex. The platform includes a catalog of digital, business, marketing and developer tools, pricing plans, and documentation for developers to connect via MCP.
image: https://www.toolyour.com/logo-icon.png
json_schemas:
- name: GetResponse
  property_count: 2
  slug: toolyour-com-get-response
jsonld:
- class_count: 1
  name: Toolyour Com Context
  property_count: 2
  slug: toolyour-com-context
layout: provider
modified: '2026-11-26'
name: ToolYour
nav: Providers
network: true
overview: 'ToolYour is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, SEO, Security, Developer Tools, and Automation.


  The ToolYour catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ToolYour''s developer surface includes authentication, getting-started guide, documentation, API reference, pricing, signup flow, and 25 more developer resources.'
plans:
- name: ToolYour Plans Pricing
  plan_count: 3
  slug: toolyour-com-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: ToolYour Rate Limits
  slug: toolyour-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: ToolYour API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: toolyour-com-rules
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 43.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.64
  coverage:
    artifact_dirs: 20
    catalog_earned: 68.2
    catalog_earned_first_party: 20.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.6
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
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ToolYour Authentication
  slug: toolyour-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ToolYour Domain Security
  slug: toolyour-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ToolYour Vulnerability Disclosure
  slug: toolyour-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: toolyour-com
tags:
- Artificial Intelligence
- SEO
- Security
- Developer Tools
- Automation
website: https://www.toolyour.com/
---
