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
  - finops
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 272
  human_in_the_loop: 1
  name: Google Ad Manager Agentic Access
  operation_count: 435
  slug: google-ad-manager-agentic-access
  summary_line: 435 operations · 272 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://admanager.googleapis.com
  baseurl_source: declared
  description: The Networks API from Google Ad Manager — 1 operation(s) for networks.
  name: Google Ad Manager Networks API
  slug: google-ad-manager-networks-api
- description: The Google Ad Manager SOAP API (version v202608) exposes services such as NetworkService, OrderService, LineItemService, InventoryService, ReportService, CreativeService and CompanyService; each servi
  name: Google Ad Manager SOAP API
  slug: google-ad-manager-soap-api
- baseURL: https://admanager.googleapis.com
  baseurl_source: declared
  description: The Operations API from Google Ad Manager — 2 operation(s) for operations.
  name: Google Ad Manager Operations API
  phrasing_intents:
  - id: admanager.operations.delete
    intent: Delete a long-running operation
    question: How do I clean up a long-running Ad Manager operation I no longer care about?
  - id: admanager.operations.list
    intent: List long-running operations
    question: Which long-running operations are still in progress across my Ad Manager account?
  phrasing_ops: 2
  slug: google-ad-manager-operations-api
artifact_total: 20
collections:
- collection_type: open
  name: Google Ad Manager adUnits API
  slug: open-google-ad-manager-adunits-api
- collection_type: open
  name: Google Ad Manager adUnits Companies API
  slug: open-google-ad-manager-companies-api
- collection_type: open
  name: Google Ad Manager adUnits Networks API
  slug: open-google-ad-manager-networks-api
- collection_type: open
  name: Google Ad Manager adUnits Orders API
  slug: open-google-ad-manager-orders-api
- collection_type: open
  name: Google Ad Manager adUnits Reports:run API
  slug: open-google-ad-manager-reports-run-api
- collection_type: open
  name: Google Ad Manager API
  slug: open-openapi
common:
- group: auth
  href: https://artifacts.apis.io/google-ad-manager/well-known/google-ad-manager-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-ad-manager-www-security.txt
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-936399807:1794444094584483
- group: design
  href: https://artifacts.apis.io/google-ad-manager/rules/google-ad-manager-rules.yml
  title: ''
  type: Spectral
  url: rules/google-ad-manager-rules.yml
- group: design
  href: https://artifacts.apis.io/google-ad-manager/rules/google-ad-manager-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-ad-manager-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-ad-manager/json-ld/google-ad-manager-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-ad-manager-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-ad-manager/vocabulary/google-ad-manager-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-ad-manager-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-ad-manager/data-model/google-ad-manager-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-ad-manager-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-ad-manager/changelog/google-ad-manager-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-ad-manager-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-ad-manager/conventions/google-ad-manager-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-ad-manager-conventions.yml
- group: start
  href: https://artifacts.apis.io/google-ad-manager/sandbox/google-ad-manager-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/google-ad-manager-sandbox.yml
- group: design
  href: https://artifacts.apis.io/google-ad-manager/lifecycle/google-ad-manager-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-ad-manager-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-ad-manager/errors/google-ad-manager-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-ad-manager-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-ad-manager/conformance/google-ad-manager-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-ad-manager-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-ad-manager/llms/google-ad-manager-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-ad-manager-llms.txt
- group: agent
  href: https://artifacts.apis.io/google-ad-manager/well-known/google-ad-manager-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-ad-manager-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-ad-manager/hosts/google-ad-manager-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-ad-manager-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-ad-manager/integrations/google-ad-manager-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-ad-manager-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-ad-manager/packages/google-ad-manager-packages.yml
  title: ''
  type: SDKs
  url: packages/google-ad-manager-packages.yml
- group: build
  href: https://artifacts.apis.io/google-ad-manager/packages/google-ad-manager-packages.yml
  title: ''
  type: Packages
  url: packages/google-ad-manager-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.google.com/accounts/TOS
- group: operate
  href: https://support.google.com/
  title: ''
  type: Support
  url: https://support.google.com/?utm_source=about&utm_medium=referral&utm_campaign=footer-link
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy?hl=en&fg=1
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.google.com/
- group: operate
  href: https://artifacts.apis.io/google-ad-manager/rate-limits/google-ad-manager-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-ad-manager-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-ad-manager/finops/google-ad-manager-finops.yml
  title: ''
  type: FinOps
  url: finops/google-ad-manager-finops.yml
- group: company
  title: ''
  type: Website
  url: https://admanager.google.com/home/
- group: agent
  href: https://artifacts.apis.io/google-ad-manager/agentic-access/google-ad-manager-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-ad-manager-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-ad-manager/security/google-ad-manager-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-ad-manager-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-ad-manager/security/google-ad-manager-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-ad-manager-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-ad-manager/authentication/google-ad-manager-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-ad-manager-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-ad-manager/scopes/google-ad-manager-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-ad-manager-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleads
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/ad-manager/api/beta/getting-started
- group: design
  href: https://artifacts.apis.io/google-ad-manager/json-ld/json-ld.yml
  title: ''
  type: JSONLD
  url: json-ld/json-ld.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/ad-manager/api/start
- group: docs
  title: ''
  type: APIReference
  url: https://developers.google.com/ad-manager/api/beta/reference/rest
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.google.com/ad-manager/api/rel_notes
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.google.com/ad-manager/api/deprecation
created: '2026-03-13'
description: The Google Ad Manager API provides programmatic access to manage Ad Manager data including ad units, companies, orders, placements, line items, creatives, reports, and targeting. It enables publishers to automate their ad operations and integrate Ad Manager with other systems.
finops:
- has_sources: false
  method: generated
  name: Google Ad Manager Finops
  primary_unit: request
  service_category: API
  slug: google-ad-manager-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-ad-manager.png
jsonld:
- class_count: 14
  name: Google Ad Manager Context
  property_count: 30
  slug: google-ad-manager-context
layout: provider
modified: '2026-05-19'
name: Google Ad Manager
nav: Providers
network: true
overview: 'Google Ad Manager is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Networks API, Operations API, and 1 more. Tagged areas include Ad Manager, Ad Operations, Ad Serving, Creative, and Line Items.


  The Google Ad Manager catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Ad Manager''s developer surface includes changelog, sandbox, support, authentication, getting-started guide, documentation, API reference, and 32 more developer resources.'
plans:
- name: Google Ad Manager Plans Pricing
  plan_count: 0
  slug: google-ad-manager-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: Google Ad Manager Rate Limits
  slug: google-ad-manager-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Ad Manager — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-ad-manager-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Google Ad Manager API Rules
  rule_count: 68
  severity_counts:
    error: 60
    hint: 0
    info: 7
    warn: 1
  slug: google-ad-manager-rules
scopes:
- name: Google Ad Manager Scopes
  scope_count: 1
  slug: google-ad-manager-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 59.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.17
  coverage:
    artifact_dirs: 36
    catalog_earned: 70.2
    catalog_earned_first_party: 8.0
    catalog_gap: 44.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 76.6
    developer_ergonomics: 62.8
    discoverability: 89.3
    operational_transparency: 54.8
  previous_composite: 59.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-ad-manager/google-ad-manager-2026-06-20T182001.png
security:
- kind: authentication
  name: Google Ad Manager Authentication
  slug: google-ad-manager-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Ad Manager Domain Security
  slug: google-ad-manager-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Ad Manager Vulnerability Disclosure
  slug: google-ad-manager-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-ad-manager
tags:
- Ad Manager
- Ad Operations
- Ad Serving
- Creative
- Line Items
- Order
- Publishers
- Targeting
website: https://admanager.google.com/home/
---
