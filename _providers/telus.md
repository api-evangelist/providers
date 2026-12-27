---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://location-api.insights.telus.com/product/insightsRequest/v1
  baseurl_source: declared
  description: 'The TELUS Insights Location API exposes de-identified, aggregated geo-intelligence derived from the TELUS mobile network across Canada. Consumers submit asynchronous count jobs — demographic, origin, '
  name: TELUS Insights Location API
  slug: telus-insights-location-api
- description: The TELUS Health Collaborative Health Record (CHR) Enterprise API is a GraphQL interface onto the CHR ambulatory-care platform used by Canadian clinics and allied health professionals. Its published i
  name: TELUS Health CHR Enterprise API
  slug: telus-health-chr-enterprise-api
artifact_total: 11
asyncapis:
- description: ''
  name: Telus Chr Event Notifications
  slug: telus-chr-event-notifications
common:
- group: operate
  href: https://artifacts.apis.io/telus/lifecycle/telus-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/telus-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/telus/hosts/telus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/telus-hosts.yml
- group: build
  href: https://artifacts.apis.io/telus/integrations/telus-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/telus-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/telus/vendors/telus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/telus-vendors.yml
- group: build
  href: https://artifacts.apis.io/telus/packages/telus-packages.yml
  title: ''
  type: SDKs
  url: packages/telus-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.telus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.insights.telus.com/
- group: docs
  title: ''
  type: APIReference
  url: https://help.inputhealth.com/en/articles/5941595-api-reference-documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://help.inputhealth.com/en/articles/6368814-enterprise-api-onboarding-overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.telus.com/
- group: operate
  title: ''
  type: Support
  url: https://support.api.telus.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/telus
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/telus
- group: company
  title: ''
  type: Blog
  url: https://www.telus.com/en/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.telus.com/en/about/privacy/commitment
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.telus.com/en/about/policies-and-disclosures/user-terms
- group: auth
  title: ''
  type: Security
  url: https://www.telus.com/en/about/security/report-a-problem
- group: build
  title: ''
  type: Postman
  url: https://docs.insights.telus.com/
- group: operate
  href: https://artifacts.apis.io/telus/changelog/telus-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/telus-changelog.yml
- group: auth
  href: https://artifacts.apis.io/telus/authentication/telus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/telus-authentication.yml
- group: auth
  href: https://artifacts.apis.io/telus/scopes/telus-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/telus-scopes.yml
- group: design
  href: https://artifacts.apis.io/telus/conventions/telus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/telus-conventions.yml
- group: design
  href: https://artifacts.apis.io/telus/errors/telus-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/telus-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/telus/rate-limits/telus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/telus-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/telus/lifecycle/telus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/telus-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/telus/conformance/telus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/telus-conformance.yml
- group: design
  href: https://artifacts.apis.io/telus/data-model/telus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/telus-data-model.yml
- group: build
  href: https://artifacts.apis.io/telus/packages/telus-packages.yml
  title: ''
  type: Packages
  url: packages/telus-packages.yml
- group: design
  href: https://artifacts.apis.io/telus/components/telus-components.yml
  title: ''
  type: Components
  url: components/telus-components.yml
- group: start
  href: https://artifacts.apis.io/telus/sandbox/telus-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/telus-sandbox.yml
- group: design
  href: https://artifacts.apis.io/telus/asyncapi/telus-chr-event-notifications.yml
  title: ''
  type: Webhooks
  url: asyncapi/telus-chr-event-notifications.yml
- group: agent
  href: https://artifacts.apis.io/telus/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/telus/well-known/telus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/telus-well-known.yml
- group: auth
  href: https://artifacts.apis.io/telus/security/telus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telus-domain-security.yml
created: '2026-07-25'
description: 'TELUS Corporation is one of Canada''s three national facilities-based telecommunications carriers, operating a nationwide mobile network alongside broadband, TV, security, health (TELUS Health) and agriculture (TELUS Agriculture & Consumer Goods) businesses from its Vancouver headquarters. In the API value chain TELUS is a network owner rather than a developer-facing platform: its API Marketplace at api.telus.com sits behind the TELUS Client Identity login, its developers.telus.com "Simplify" portal is an internal/partner surface that refuses anonymous requests, and its IoT Marketplace is a login wall. Two TELUS APIs are nonetheless documented in the open, and neither is on a telus.com property. The TELUS Insights Location API publishes a 27-operation reference through Postman Documenter and runs a live OAuth2-protected gateway. The TELUS Health Collaborative Health Record (CHR) Enterprise API is a substantial GraphQL platform — 505 types, 64 queries, 49 mutations and a 21-topic
  signed webhook service — whose full introspection document is anonymously fetchable from apidocs.ca.inputhealth.com, making it the only machine-readable API contract TELUS publishes anywhere. Both are gated commercially: Insights credentials come from a sales-led ticket in the Insights Portal, and CHR Enterprise API access is a paid feature enabled per clinic account after a contract and a privacy questionnaire. TELUS is a named participant in the CAMARA project and appears in the CAMARA landscape as an operator, but it publishes no first-party CAMARA endpoint — its Number Verification and SIM Swap network APIs reach developers indirectly through EnStream LP, the Bell/Rogers/TELUS identity joint venture, which feeds Aduna and from there CPaaS channels such as Vonage. TELUS is partner-gated and, for network APIs, reachable only through aggregators.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: TELUS
nav: Providers
network: true
overview: 'TELUS is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Insights Location API, and 1 more. Tagged areas include Telecommunications, Canada, Mobile Network Operator, Broadband, and Network APIs.


  The TELUS catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  TELUS''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, authentication, and 27 more developer resources.'
random_paper: 37
rate_limits:
- limit_count: 4
  name: TELUS Rate Limits
  slug: telus-rate-limits
scopes:
- name: TELUS Scopes
  scope_count: 1
  slug: telus-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 20.4
      score: 30.2
      weight: 0.15
    base: 48.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.46
  coverage:
    artifact_dirs: 28
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 51.0
    developer_ergonomics: 73.8
    discoverability: 66.1
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 50.4
  provenance:
    conformance: first-party
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TELUS Authentication
  slug: telus-authentication
  summary_line: oauth2/http · 4 schemes
- kind: domain-security
  name: TELUS Domain Security
  slug: telus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TELUS Vulnerability Disclosure
  slug: telus-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: book-a-chr-appointment
  slug: telus-chr-book-appointment
  url: https://artifacts.apis.io/telus/skills/telus-chr-book-appointment.md
- name: consume-chr-event-notifications
  slug: telus-chr-event-notifications
  url: https://artifacts.apis.io/telus/skills/telus-chr-event-notifications.md
- name: run-a-telus-insights-study-zone-analysis
  slug: telus-insights-study-zone-analysis
  url: https://artifacts.apis.io/telus/skills/telus-insights-study-zone-analysis.md
slug: telus
tags:
- Telecommunications
- Canada
- Mobile Network Operator
- Broadband
- Network APIs
- CAMARA
- Open Gateway
- SIM Swap
- Identity Verification
- Location Intelligence
- IoT
- 5G
- Healthcare
- Electronic Health Records
- GraphQL
- Webhook
- Geospatial
website: https://www.telus.com/
---
