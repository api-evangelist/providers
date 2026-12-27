---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read‑only email API for AI agents, allowing retrieval of verification codes and message summaries via HTTP. Base URL is https://mail.zoomfort.com/api/v1 as documented in the Quick start guide.
  name: Zoomfort Mail API
  slug: zoomfort-mail-api
- baseURL: https://mail.zoomfort.com
  baseurl_source: declared
  description: Zoomfort API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Zoomfort API
  slug: zoomfort-com-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/zoomfort-com/capabilities/zoomfort-com-capability-edges.yml
  title: Zoomfort Business Capability Map
  type: CapabilityMap
  url: capabilities/zoomfort-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/zoomfort-com/rate-limits/zoomfort-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zoomfort-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zoomfort-com/plans/zoomfort-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zoomfort-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zoomfort-com/rules/zoomfort-com-rules.yml
  title: ''
  type: Spectral
  url: rules/zoomfort-com-rules.yml
- group: design
  href: https://artifacts.apis.io/zoomfort-com/json-ld/zoomfort-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zoomfort-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/zoomfort-com/vocabulary/zoomfort-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zoomfort-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zoomfort-com/data-model/zoomfort-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zoomfort-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/zoomfort-com/conventions/zoomfort-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zoomfort-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/zoomfort-com/authentication/zoomfort-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zoomfort-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/zoomfort-com/errors/zoomfort-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zoomfort-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zoomfort-com/conformance/zoomfort-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zoomfort-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zoomfort-com/llms/zoomfort-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zoomfort-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/zoomfort-com/well-known/zoomfort-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zoomfort-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/zoomfort-com/hosts/zoomfort-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zoomfort-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zoomfort-com/vendors/zoomfort-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zoomfort-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://zoomfort.com/app/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://zoomfort.com/docs#quick-start
- group: auth
  href: https://artifacts.apis.io/zoomfort-com/security/zoomfort-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoomfort-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zoomfort.com/
- group: docs
  title: ''
  type: Documentation
  url: https://zoomfort.com/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zoomfort.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zoomfort.com/privacy
coverage:
  checked: '2026-11-29'
  detail: Documentation provides example curl commands but no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://zoomfort.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: Zoomfort provides a dedicated email inbox service designed for AI agents, allowing each agent to have its own email address on a subdomain. The platform checks incoming mail for SPF, DKIM, and DMARC, extracts verification codes, and offers optional quarantine and digest features. It supports read‑only access via a simple HTTP API, enabling agents to retrieve codes or message summaries without exposing raw email content, thereby reducing token usage and enhancing security. Zoomfort is operated by Chronicle Digital Solutions Limited in Hong Kong and offers free and paid plans with configurable retention periods.
image: https://zoomfort.com/og-image.png
json_schemas:
- name: GetApiV1CodeResponse
  property_count: 5
  slug: zoomfort-com-get-api-v1-code-response
- name: GetApiV1MessagesSampleMessageResponse
  property_count: 13
  slug: zoomfort-com-get-api-v1-messages-sample-message-response
- name: GetLinkResponse
  property_count: 8
  slug: zoomfort-com-get-link-response
- name: GetMessagesIdResponse
  property_count: 11
  slug: zoomfort-com-get-messages-id-response
- name: GetStatsResponse
  property_count: 10
  slug: zoomfort-com-get-stats-response
- name: PostApiV1CodeResponse
  property_count: 5
  slug: zoomfort-com-post-api-v1-code-response
jsonld:
- class_count: 14
  name: Zoomfort Com Context
  property_count: 34
  slug: zoomfort-com-context
layout: provider
modified: '2026-11-29'
name: Zoomfort
nav: Providers
network: true
overview: 'Zoomfort is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Artificial Intelligence, Inbox, and Automation.


  The Zoomfort catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zoomfort''s developer surface includes authentication, signup flow, getting-started guide, documentation, and 18 more developer resources.'
plans:
- name: Zoomfort Plans Pricing
  plan_count: 3
  slug: zoomfort-com-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: Zoomfort Rate Limits
  slug: zoomfort-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Zoomfort API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: zoomfort-com-rules
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    base: 38.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.87
  coverage:
    artifact_dirs: 22
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.9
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
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Zoomfort Authentication
  slug: zoomfort-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Zoomfort Domain Security
  slug: zoomfort-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zoomfort-com
tags:
- Company
- Email
- Artificial Intelligence
- Inbox
- Automation
website: https://zoomfort.com/
---
