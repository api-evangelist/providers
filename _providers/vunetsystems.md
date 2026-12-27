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
  - scopes
  - security
  trial: false
  try_now: false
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
    idempotency: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: vuSmartMaps exposes APIs that external applications and OmniAgent call with a Service Account API key (format vun_ plus 40 hex characters) sent as a Bearer token, per the VuNet docs; API Identities is
  name: vuSmartMaps API
  slug: vusmartmaps-api
- description: VuNet Systems API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: VuNet Systems API
  slug: vunetsystems-api
artifact_total: 10
common:
- group: build
  href: https://artifacts.apis.io/vunetsystems/integrations/vunetsystems-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vunetsystems-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/vunetsystems/plans/vunetsystems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vunetsystems-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vunetsystems/rules/vunetsystems-rules.yml
  title: ''
  type: Spectral
  url: rules/vunetsystems-rules.yml
- group: design
  href: https://artifacts.apis.io/vunetsystems/json-ld/vunetsystems-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vunetsystems-context.jsonld
- group: design
  href: https://artifacts.apis.io/vunetsystems/vocabulary/vunetsystems-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vunetsystems-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vunetsystems/data-model/vunetsystems-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vunetsystems-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vunetsystems/changelog/vunetsystems-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vunetsystems-changelog.yml
- group: auth
  href: https://artifacts.apis.io/vunetsystems/authentication/vunetsystems-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vunetsystems-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vunetsystems/scopes/vunetsystems-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vunetsystems-scopes.yml
- group: design
  href: https://artifacts.apis.io/vunetsystems/lifecycle/vunetsystems-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vunetsystems-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vunetsystems/conformance/vunetsystems-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vunetsystems-conformance.yml
- group: other
  href: https://artifacts.apis.io/vunetsystems/hosts/vunetsystems-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vunetsystems-hosts.yml
- group: other
  href: https://artifacts.apis.io/vunetsystems/vendors/vunetsystems-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vunetsystems-vendors.yml
- group: build
  href: https://artifacts.apis.io/vunetsystems/packages/vunetsystems-packages.yml
  title: ''
  type: SDKs
  url: packages/vunetsystems-packages.yml
- group: build
  href: https://artifacts.apis.io/vunetsystems/packages/vunetsystems-packages.yml
  title: ''
  type: Packages
  url: packages/vunetsystems-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://vunetsystems.com/newsroom
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.vunetsystems.com/docs/user-guide/O11ySources-get-started
- group: auth
  href: https://artifacts.apis.io/vunetsystems/security/vunetsystems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vunetsystems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vunetsystems.com/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.vunetsystems.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://vunetsystems.com/blogs-vunet-systems
- group: commercial
  title: ''
  type: Pricing
  url: https://vunetsystems.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://vunetsystems.com/company/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://vunetsystems.com/schedule-a-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vunetsystems.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vunetsystems.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vunetsystems
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vunet-systems
- group: other
  title: ''
  type: X
  url: https://x.com/vunetsystems
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/vunetsystems
coverage:
  checked: '2026-12-24'
  detail: The learn.vunetsystems.com docs (1,926 sitemap pages) say vuSmartMaps APIs take vun_ Service Account keys as Bearer tokens, but no page documents an endpoint, base URL or spec, and no OpenAPI/AsyncAPI/GraphQL was found on vunetsystems.com, learn.vunetsystems.com or the vunetsystems GitHub org.
  evidence:
  - status: 200
    url: https://learn.vunetsystems.com/docs/sitemap.xml
  - status: 200
    url: https://learn.vunetsystems.com/docs/user-guide/platform-guide/account-mgmt/identity-and-access/api-keys
  - status: 200
    url: https://learn.vunetsystems.com/docs/user-guide/platform-guide/platform-settings/api-identities/
  - status: 200
    url: https://vunetsystems.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: VuNet Systems is a Bangalore, India based business-centric observability company. Its vuSmartMaps platform combines full-stack AI/ML and big data analytics to monitor applications, infrastructure, logs and transactions at scale, with products such as vuApp360, vuInfra360, vuLogX, vuTxn360 and VuNet AI, and solutions focused on banking, payments, lending and trading journeys for unified business journey observability.
image: https://cdn.prod.website-files.com/6909c955a396353321282bb0/696875367a6acaa7ac1e8f3d_vunet-og-image.png
json_schemas:
- name: PostApiTestRequest
  property_count: 1
  slug: vunetsystems-post-api-test-request
jsonld:
- class_count: 1
  name: Vunetsystems Context
  property_count: 1
  slug: vunetsystems-context
layout: provider
modified: '2026-12-24'
name: VuNet Systems
nav: Providers
network: true
overview: 'VuNet Systems is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Observability, AIOps, Monitoring, and Log Analytics.


  The VuNet Systems catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VuNet Systems'' developer surface includes changelog, authentication, getting-started guide, documentation, engineering blog, pricing, support, and 23 more developer resources.'
plans:
- name: VuNet Systems Plans Pricing
  plan_count: 4
  slug: vunetsystems-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: VuNet Systems Rate Limits
  slug: vunetsystems-rate-limits
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: VuNet Systems API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: vunetsystems-rules
scopes:
- name: VuNet Systems Scopes
  scope_count: 4
  slug: vunetsystems-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.62
      facet: regulatory
      mean: 20.4
      score: 24.5
      weight: 0.15
    base: 37.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.86
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 46.5
    discoverability: 58.9
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: VuNet Systems Authentication
  slug: vunetsystems-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: VuNet Systems Domain Security
  slug: vunetsystems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vunetsystems
tags:
- Company
- Observability
- AIOps
- Monitoring
- Log Analytics
- Banking
- Payments
- Fintech
website: https://vunetsystems.com/
---
