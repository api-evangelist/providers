---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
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
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 25.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://gifts.zest.co/api/partners
  baseurl_source: declared
  description: Read-only partner API that returns paginated row data from reports a brand has saved in the Zest dashboard (Child Orders, Transactions, Taxes, Marketing, Outstanding Inventory), authenticated with a Z
  name: Zest Partners API
  slug: zest-partners-api
artifact_total: 12
common:
- group: auth
  href: https://artifacts.apis.io/zest-co/well-known/zest-co-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zest-co-help-security.txt
- group: operate
  href: https://artifacts.apis.io/zest-co/rate-limits/zest-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zest-co-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/zest-co/rules/zest-co-rules.yml
  title: ''
  type: Spectral
  url: rules/zest-co-rules.yml
- group: design
  href: https://artifacts.apis.io/zest-co/json-ld/zest-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zest-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/zest-co/vocabulary/zest-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zest-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zest-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zest-co/data-model/zest-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zest-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/zest-co/conventions/zest-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zest-co-conventions.yml
- group: start
  href: https://artifacts.apis.io/zest-co/sandbox/zest-co-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/zest-co-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/zest-co/security/zest-co-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zest-co-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zest-co/authentication/zest-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zest-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/zest-co/lifecycle/zest-co-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zest-co-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zest-co/errors/zest-co-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/zest-co-error-codes.yml
- group: design
  href: https://artifacts.apis.io/zest-co/conformance/zest-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zest-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zest-co/llms/zest-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zest-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/zest-co/well-known/zest-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zest-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/zest-co/hosts/zest-co-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zest-co-hosts.yml
- group: build
  href: https://artifacts.apis.io/zest-co/integrations/zest-co-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/zest-co-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zest-co/vendors/zest-co-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zest-co-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zest-co/security/zest-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zest-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zest.co
- group: docs
  title: ''
  type: Documentation
  url: https://help.zest.co/en/articles/14041095-how-to-access-storefront-report-data-via-api
- group: operate
  title: ''
  type: Support
  url: https://help.zest.co/en/
- group: company
  title: ''
  type: Blog
  url: https://www.zest.co/blog
- group: start
  title: ''
  type: Login
  url: https://gifts.zest.co/partners/signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zest.co/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zest.co/legal/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://www.zest.co/status
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/zest-co
- group: operate
  title: ''
  type: Contact
  url: https://www.zest.co/contact
- group: company
  title: ''
  type: About
  url: https://www.zest.co/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.zest.co/legal/privacy-policy
created: '2026-12-24'
description: Zest is an online gifting platform for ecommerce brands, founded in 2022 and backed by GV, that adds multiship checkout, printed and digital gift notes, self-service corporate gifting storefronts, e-gifting and concierge order management to stores on Shopify and other ecommerce platforms. Partner brands can request an API key from Zest to pull saved-report data (orders, transactions, taxes, marketing, inventory) into their own systems.
image: https://cdn.prod.website-files.com/623e462647bc8e4a95aed6fc/6aa1739e435ff6f7d935dd73_favicon.png
json_schemas:
- name: GetApiPartnersHealthCheckResponse
  property_count: 2
  slug: zest-co-get-api-partners-health-check-response
- name: PostApiPartnersReportDataRequest
  property_count: 3
  slug: zest-co-post-api-partners-report-data-request
- name: PostApiPartnersReportDataResponse
  property_count: 2
  slug: zest-co-post-api-partners-report-data-response
jsonld:
- class_count: 3
  name: Zest Co Context
  property_count: 7
  slug: zest-co-context
layout: provider
modified: '2026-12-24'
name: Zest
nav: Providers
network: true
overview: 'Zest is listed with 1 API on the [APIs.io](https://apis.io/) network: Partners API. Tagged areas include Company, Gifting, Corporate Gifting, E-Commerce, and Shopify.


  The Zest catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zest''s developer surface includes sandbox, authentication, documentation, support, engineering blog, and 27 more developer resources.'
plans:
- name: Zest Plans Pricing
  plan_count: 0
  slug: zest-co-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: Zest Rate Limits
  slug: zest-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Zest API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: zest-co-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 19.5
      score: 31.9
      weight: 0.15
    base: 36.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.56
  coverage:
    artifact_dirs: 24
    catalog_earned: 64.8
    catalog_earned_first_party: 8.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 36.6
    discoverability: 83.9
    operational_transparency: 42.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Zest Authentication
  slug: zest-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Zest Domain Security
  slug: zest-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zest Trust Center
  slug: zest-co-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: zest-co-export-saved-report
  slug: zest-co-export-saved-report
  url: https://artifacts.apis.io/zest-co/skills/zest-co-export-saved-report.md
slug: zest-co
tags:
- Company
- Gifting
- Corporate Gifting
- E-Commerce
- Shopify
- Checkout
- Reporting
website: https://www.zest.co
---
