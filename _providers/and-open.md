---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: '&Open Agentic Access'
  operation_count: 14
  slug: and-open-agentic-access
  summary_line: 14 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.andopen.co
  baseurl_source: declared
  description: Browse campaigns and their gift collections.
  name: '&Open Campaigns API'
  slug: and-open-campaigns-api
- baseURL: https://api.andopen.co
  baseurl_source: declared
  description: Browse the cost centres your teams can charge a gift send to.
  name: '&Open Cost centres API'
  slug: and-open-cost-centres-api
- baseURL: https://api.andopen.co
  baseurl_source: declared
  description: OAuth metadata a client reads before it holds a token. Unauthenticated, and the only operation that takes no `AndOpen-API-Version` header.
  name: '&Open Discovery API'
  slug: and-open-discovery-api
- baseURL: https://api.andopen.co
  baseurl_source: declared
  description: Create, list, retrieve and cancel gift requests.
  name: '&Open Gift Requests API'
  slug: and-open-gift-requests-api
- baseURL: https://api.andopen.co
  baseurl_source: declared
  description: Browse the purchase orders your teams can charge a gift send to.
  name: '&Open Purchase orders API'
  slug: and-open-purchase-orders-api
- baseURL: https://api.andopen.co
  baseurl_source: declared
  description: Browse the themes a gift's invitation and landing page can use.
  name: '&Open Themes API'
  slug: and-open-themes-api
- baseURL: https://api.andopen.co
  baseurl_source: declared
  description: Read users and their budgets.
  name: '&Open Users API'
  slug: and-open-users-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/and-open/agentic-access/and-open-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/and-open-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/and-open/rate-limits/and-open-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/and-open-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/and-open/plans/and-open-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/and-open-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/and-open/rules/and-open-rules.yml
  title: ''
  type: Spectral
  url: rules/and-open-rules.yml
- group: design
  href: https://artifacts.apis.io/and-open/json-ld/and-open-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/and-open-context.jsonld
- group: design
  href: https://artifacts.apis.io/and-open/vocabulary/and-open-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/and-open-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/and-open/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/and-open/data-model/and-open-data-model.yml
  title: ''
  type: DataModel
  url: data-model/and-open-data-model.yml
- group: operate
  href: https://artifacts.apis.io/and-open/changelog/and-open-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/and-open-changelog.yml
- group: design
  href: https://artifacts.apis.io/and-open/conventions/and-open-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/and-open-conventions.yml
- group: design
  href: https://artifacts.apis.io/and-open/conventions/and-open-conventions.yml
  title: ''
  type: Conventions
  url: conventions/and-open-conventions.yml
- group: start
  href: https://artifacts.apis.io/and-open/sandbox/and-open-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/and-open-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/and-open/scopes/and-open-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/and-open-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.andopen.co/docs/oauth
- group: design
  href: https://artifacts.apis.io/and-open/lifecycle/and-open-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/and-open-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/and-open/errors/and-open-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/and-open-error-codes.yml
- group: design
  href: https://artifacts.apis.io/and-open/errors/and-open-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/and-open-problem-types.yml
- group: design
  href: https://artifacts.apis.io/and-open/conformance/and-open-conformance.yml
  title: ''
  type: Conformance
  url: conformance/and-open-conformance.yml
- group: other
  href: https://artifacts.apis.io/and-open/overlays/and-open-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/and-open-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/and-open/llms/and-open-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/and-open-llms.txt
- group: build
  href: https://artifacts.apis.io/and-open/mcp/and-open-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/and-open-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/and-open/well-known/and-open-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/and-open-help-security.txt
- group: agent
  href: https://artifacts.apis.io/and-open/well-known/and-open-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/and-open-well-known.yml
- group: other
  href: https://artifacts.apis.io/and-open/hosts/and-open-hosts.yml
  title: ''
  type: Hosts
  url: hosts/and-open-hosts.yml
- group: build
  href: https://artifacts.apis.io/and-open/integrations/and-open-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/and-open-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/and-open/vendors/and-open-vendors.yml
  title: ''
  type: Vendors
  url: vendors/and-open-vendors.yml
- group: auth
  href: https://artifacts.apis.io/and-open/authentication/and-open-authentication.yml
  title: ''
  type: Authentication
  url: authentication/and-open-authentication.yml
- group: auth
  href: https://artifacts.apis.io/and-open/security/and-open-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/and-open-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://andopen.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.andopen.co/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.andopen.co/docs/intro
- group: docs
  title: ''
  type: APIReference
  url: https://developers.andopen.co/docs/intro
- group: auth
  title: ''
  type: Authentication
  url: https://developers.andopen.co/docs/authentication
- group: design
  title: ''
  type: Webhooks
  url: https://developers.andopen.co/docs/webhooks
- group: agent
  title: ''
  type: LLMsTxt
  url: https://developers.andopen.co/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://andopen.co/get-started
- group: operate
  title: ''
  type: Support
  url: https://andopen.co/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.andopen.co/en/
- group: company
  title: ''
  type: Blog
  url: https://andopen.co/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://andopen.co/product/pricing
- group: start
  title: ''
  type: Login
  url: https://login.andopen.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://andopen.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://andopen.co/privacy
- group: auth
  title: ''
  type: Security
  url: https://andopen.co/security
- group: other
  title: ''
  type: X
  url: https://x.com/andopen_
created: '2026-12-09'
description: '&Open is a global business gifting platform that helps companies build relationships with employees, customers and partners through curated gifting experiences. Its developer API is a RESTful JSON API, versioned by date through the AndOpen-API-Version header and secured with OAuth bearer tokens. It lets businesses create, retrieve and cancel gift requests, browse campaigns and themes, read users, cost centres and purchase orders, and receive webhooks, so gifting can be automated inside their own software.'
image: https://cdn.sanity.io/images/oghxjkqh/production/5aea83e1a7081f0b3652340b1c6227e27bd88afb-1200x675.png
json_schemas:
- name: Campaign
  property_count: 20
  slug: and-open-campaign
- name: CreateGiftRequest
  property_count: 9
  slug: and-open-create-gift-request
- name: GiftRequest
  property_count: 23
  slug: and-open-gift-request
- name: ProtectedResourceMetadata
  property_count: 4
  slug: and-open-protected-resource-metadata
- name: Theme
  property_count: 9
  slug: and-open-theme
- name: User
  property_count: 7
  slug: and-open-user
jsonld:
- class_count: 41
  name: And Open Context
  property_count: 136
  slug: and-open-context
layout: provider
modified: '2026-12-09'
name: '&Open'
nav: Providers
network: true
overview: '&Open publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Campaigns API, Cost centres API, Discovery API, and 4 more. Tagged areas include Company, Gifting, Corporate Gifting, Employee Engagement, and Customer Engagement.


  The &Open catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  &Open''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 38 more developer resources.'
plans:
- name: '&Open Plans Pricing'
  plan_count: 2
  slug: and-open-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 4
  name: '&Open Rate Limits'
  slug: and-open-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: '&Open API Rules'
  rule_count: 65
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 10
  slug: and-open-rules
scopes:
- name: '&Open Scopes'
  scope_count: 1
  slug: and-open-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 66.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.23
      facet: regulatory
      mean: 15.1
      score: 36.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.33
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 75.3
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 66.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: '&Open Authentication'
  slug: and-open-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: '&Open Domain Security'
  slug: and-open-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: and-open-cancel-a-gift
  slug: and-open-cancel-a-gift
  url: https://artifacts.apis.io/and-open/skills/and-open-cancel-a-gift.md
- name: and-open-review-gifting-activity
  slug: and-open-review-gifting-activity
  url: https://artifacts.apis.io/and-open/skills/and-open-review-gifting-activity.md
- name: and-open-send-a-gift
  slug: and-open-send-a-gift
  url: https://artifacts.apis.io/and-open/skills/and-open-send-a-gift.md
slug: and-open
tags:
- Company
- Gifting
- Corporate Gifting
- Employee Engagement
- Customer Engagement
- Rewards
- REST API
- Webhook
website: https://andopen.co/
---
