---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Nursa's OpenID Connect / OAuth 2.0 authorization server. Issues the JWT access tokens the Nursa Public API requires, supports the authorization code (with and without PKCE), resource owner password, i
  name: Nursa Authorization Server
  slug: auth
- baseURL: https://public-api.prod.nursa.com
  baseurl_source: declared
  description: The Clinicians API from Nursa — 4 operation(s) for clinicians.
  name: Nursa Clinicians API
  slug: nursa-clinicians-api
- baseURL: https://public-api.prod.nursa.com
  baseurl_source: declared
  description: The Downloads API from Nursa — 1 operation(s) for downloads.
  name: Nursa Downloads API
  slug: nursa-downloads-api
- baseURL: https://public-api.prod.nursa.com
  baseurl_source: declared
  description: The Facilities API from Nursa — 8 operation(s) for facilities.
  name: Nursa Facilities API
  slug: nursa-facilities-api
- baseURL: https://public-api.prod.nursa.com
  baseurl_source: declared
  description: The Facilities webhooks API from Nursa — 2 operation(s) for facilities webhooks.
  name: Nursa Facilities webhooks API
  slug: nursa-facilities-webhooks-api
- baseURL: https://public-api.prod.nursa.com
  baseurl_source: declared
  description: The Licenses API from Nursa — 1 operation(s) for licenses.
  name: Nursa Licenses API
  slug: nursa-licenses-api
- baseURL: https://public-api.prod.nursa.com
  baseurl_source: declared
  description: The Marketplace API from Nursa — 6 operation(s) for marketplace.
  name: Nursa Marketplace API
  slug: nursa-marketplace-api
- baseURL: https://public-api.prod.nursa.com
  baseurl_source: declared
  description: The Scheduled shifts API from Nursa — 2 operation(s) for scheduled shifts.
  name: Nursa Scheduled shifts API
  slug: nursa-scheduled-shifts-api
- baseURL: https://public-api.prod.nursa.com
  baseurl_source: declared
  description: The Shift reports API from Nursa — 4 operation(s) for shift reports.
  name: Nursa Shift reports API
  slug: nursa-shift-reports-api
- baseURL: https://public-api.prod.nursa.com
  baseurl_source: declared
  description: The Shift requests API from Nursa — 2 operation(s) for shift requests.
  name: Nursa Shift requests API
  slug: nursa-shift-requests-api
- baseURL: https://public-api.prod.nursa.com
  baseurl_source: declared
  description: The Shifts API from Nursa — 1 operation(s) for shifts.
  name: Nursa Shifts API
  slug: nursa-shifts-api
- baseURL: https://public-api.prod.nursa.com
  baseurl_source: declared
  description: The Support API from Nursa — 1 operation(s) for support.
  name: Nursa Support API
  slug: nursa-support-api
- baseURL: https://public-api.prod.nursa.com
  baseurl_source: declared
  description: The User webhooks API from Nursa — 2 operation(s) for user webhooks.
  name: Nursa User webhooks API
  slug: nursa-user-webhooks-api
- baseURL: https://public-api.prod.nursa.com
  baseurl_source: declared
  description: The Webhook logs API from Nursa — 1 operation(s) for webhook logs.
  name: Nursa Webhook logs API
  slug: nursa-webhook-logs-api
artifact_total: 40
asyncapis:
- description: ''
  name: Nursa Public Api V2 Webhooks
  slug: nursa-public-api-v2-webhooks
collections:
- collection_type: open
  name: Nursa Public API V2 Clinicians API
  slug: open-nursa-clinicians-api
- collection_type: open
  name: Nursa Public API V2 Downloads API
  slug: open-nursa-downloads-api
- collection_type: open
  name: Nursa Public API V2 Facilities API
  slug: open-nursa-facilities-api
- collection_type: open
  name: Nursa Public API V2 Facilities webhooks API
  slug: open-nursa-facilities-webhooks-api
- collection_type: open
  name: Nursa Public API V2 Licenses API
  slug: open-nursa-licenses-api
- collection_type: open
  name: Nursa Public API V2 Marketplace API
  slug: open-nursa-marketplace-api
- collection_type: open
  name: Nursa Public API V2 Scheduled shifts API
  slug: open-nursa-scheduled-shifts-api
- collection_type: open
  name: Nursa Public API V2 Shift reports API
  slug: open-nursa-shift-reports-api
- collection_type: open
  name: Nursa Public API V2 Shift requests API
  slug: open-nursa-shift-requests-api
- collection_type: open
  name: Nursa Public API V2 Shifts API
  slug: open-nursa-shifts-api
- collection_type: open
  name: Nursa Public API V2 Support API
  slug: open-nursa-support-api
- collection_type: open
  name: Nursa Public API V2 User webhooks API
  slug: open-nursa-user-webhooks-api
- collection_type: open
  name: Nursa Public API V2 Webhook logs API
  slug: open-nursa-webhook-logs-api
common:
- group: other
  href: https://artifacts.apis.io/nursa/capabilities/nursa-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/nursa-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/nursa/plans/nursa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nursa-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://nursa.com/blog/rss.xml
- group: agent
  href: https://artifacts.apis.io/nursa/mcp/nursa-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nursa-mcp.yml
- group: auth
  href: https://artifacts.apis.io/nursa/security/nursa-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nursa-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nursa/security/nursa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nursa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nursa.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://nursa.com/developers/start-here
- group: start
  title: ''
  type: Portal
  url: https://developers.prod.nursa.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nursa.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nursa.com/pages/api/nursa-public-api-v-2
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nursa.com/docs/Integration%20Guideline/First%20steps/
- group: start
  title: ''
  type: SignUp
  url: https://nursa.com/signup/facility
- group: start
  title: ''
  type: Login
  url: https://app.nursa.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://nursa.com/facility/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nursa.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nursa.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://nursa.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://community.nursa.com/help-center/
- group: operate
  title: ''
  type: Community
  url: https://community.nursa.com/
- group: company
  title: ''
  type: Blog
  url: https://nursa.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nursa-com
- group: auth
  title: ''
  type: Compliance
  url: https://trust.nursa.com/
- group: agent
  href: https://artifacts.apis.io/nursa/llms/nursa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nursa-llms.txt
- group: start
  href: https://artifacts.apis.io/nursa/sandbox/nursa-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nursa-sandbox.yml
- group: design
  href: https://artifacts.apis.io/nursa/conventions/nursa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nursa-conventions.yml
- group: design
  href: https://artifacts.apis.io/nursa/conformance/nursa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nursa-conformance.yml
- group: design
  href: https://artifacts.apis.io/nursa/lifecycle/nursa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nursa-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/nursa/well-known/nursa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nursa-well-known.yml
- group: auth
  href: https://artifacts.apis.io/nursa/scopes/nursa-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nursa-scopes.yml
- group: agent
  href: https://artifacts.apis.io/nursa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/nursa/packages/nursa-packages.yml
  title: ''
  type: Packages
  url: packages/nursa-packages.yml
- group: docs
  href: https://artifacts.apis.io/nursa/openapi/_original/nursa-public-api-v2-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/nursa-public-api-v2-openapi.yml
- group: auth
  href: https://artifacts.apis.io/nursa/authentication/nursa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nursa-authentication.yml
- group: design
  href: https://artifacts.apis.io/nursa/asyncapi/nursa-public-api-v2-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nursa-public-api-v2-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nursa/errors/nursa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nursa-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/nursa/rate-limits/nursa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nursa-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/nursa/data-model/nursa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nursa-data-model.yml
- group: other
  href: https://artifacts.apis.io/nursa/overlays/nursa-public-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nursa-public-api-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nursa/privacy/nursa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nursa-privacy-policy.yml
created: '2026-08-04'
description: Nursa is a healthcare staffing marketplace, founded in Salt Lake City in 2019, that connects credentialed per diem (PRN) clinicians — registered nurses, licensed practical nurses, certified nursing assistants, certified medication aides and allied professionals — directly with hospitals, skilled nursing facilities, long-term and post-acute care providers, removing the traditional staffing agency from the middle. Facilities post open shifts and set their own rates, clinicians browse and request shifts, and both sides settle through Nursa's shift-report flow. Nursa publishes a Public API V2 (REST, JWT bearer, with an OpenID Connect / OAuth 2.0 authorization server) so workforce-management and scheduling platforms can post shifts, review requests, schedule clinicians, read clinician credentials and subscribe to webhooks — the integration surface behind its Covr, StaffLion, Dropstat, Maple and UKG partnerships. The company is accredited by The Joint Commission and reports more than
  4,500 facilities and 500,000 clinicians nationwide.
finops:
- has_sources: true
  method: derived
  name: Nursa Finops
  primary_unit: ''
  service_category: ''
  slug: nursa-finops
  template: true
image: https://cdn.prod.website-files.com/636e7f8063d6538dea5ca1e4/63e3d5253bcbd6e2b35efeee_logo-horizontal-color.svg
layout: provider
modified: '2026-10-06'
name: Nursa
nav: Providers
network: true
overview: 'Nursa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Clinicians API, Downloads API, Facilities API, and 11 more. Tagged areas include Company, Healthcare, Health, Staffing, and Nursing.


  The Nursa catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Nursa''s developer surface includes developer portal, documentation, API reference, getting-started guide, signup flow, pricing, support, and 33 more developer resources.'
plans:
- name: Nursa Plans Pricing
  plan_count: 0
  slug: nursa-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Nursa Rate Limits
  slug: nursa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Nursa API Rules
  rule_count: 63
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 8
  slug: nursa-rules
scopes:
- name: Nursa Scopes
  scope_count: 26
  slug: nursa-scopes
  summary_line: 26 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 54.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.99
      facet: regulatory
      mean: 12.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.78
  coverage:
    artifact_dirs: 34
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 61.7
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 55.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 32.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nursa/nursa-2026-08-07T185748.png
security:
- kind: authentication
  name: Nursa Authentication
  slug: nursa-authentication
  summary_line: http/openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: Nursa Domain Security
  slug: nursa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Nursa Trust Center
  slug: nursa-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: Onboard a facility onto the Nursa API
  slug: nursa-onboard-a-facility
- name: Post and fill a per diem shift on Nursa
  slug: nursa-post-and-fill-a-shift
- name: Reconcile a Nursa shift report
  slug: nursa-reconcile-shift-reports
- name: Subscribe to and verify Nursa webhooks
  slug: nursa-subscribe-to-webhooks
slug: nursa
tags:
- Company
- Healthcare
- Health
- Staffing
- Nursing
- Marketplace
- Workforce Management
- Scheduling
- Human Resources
- Per Diem
- Shifts
- Webhook
website: https://nursa.com/
---
