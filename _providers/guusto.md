---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Guusto Agentic Access
  operation_count: 8
  slug: guusto-agentic-access
  summary_line: 8 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.guusto.com/api/v1
  baseurl_source: declared
  description: Retrieve available reward budget balances.
  name: Guusto Account Budget API
  slug: guusto-account-budget-api
- baseURL: https://api.guusto.com/api/v1
  baseurl_source: declared
  description: Order digital gifts and track order status.
  name: Guusto Order Gift API
  slug: guusto-order-gift-api
- baseURL: https://api.guusto.com/api/v1
  baseurl_source: declared
  description: Recognition activity and manager-insight reports.
  name: Guusto Reports API
  slug: guusto-reports-api
artifact_total: 22
collections:
- collection_type: open
  name: Guusto Gifts Account Budget API
  slug: open-guusto-account-budget-api
- collection_type: open
  name: Guusto Gifts Account Budget Order Gift API
  slug: open-guusto-order-gift-api
- collection_type: open
  name: Guusto Gifts Account Budget Reports API
  slug: open-guusto-reports-api
- collection_type: open
  name: Guusto Gifts API
  slug: open-guusto
common:
- group: design
  href: https://artifacts.apis.io/guusto/rules/guusto-rules.yml
  title: ''
  type: Spectral
  url: rules/guusto-rules.yml
- group: design
  href: https://artifacts.apis.io/guusto/json-ld/guusto-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/guusto-context.jsonld
- group: design
  href: https://artifacts.apis.io/guusto/vocabulary/guusto-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/guusto-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/guusto/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/guusto/data-model/guusto-data-model.yml
  title: ''
  type: DataModel
  url: data-model/guusto-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.guusto.com/
- group: design
  href: https://artifacts.apis.io/guusto/errors/guusto-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/guusto-problem-types.yml
- group: design
  href: https://artifacts.apis.io/guusto/conformance/guusto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/guusto-conformance.yml
- group: agent
  href: https://artifacts.apis.io/guusto/llms/guusto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/guusto-llms.txt
- group: auth
  href: https://artifacts.apis.io/guusto/well-known/guusto-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/guusto-help-security.txt
- group: agent
  href: https://artifacts.apis.io/guusto/well-known/guusto-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/guusto-well-known.yml
- group: other
  href: https://artifacts.apis.io/guusto/hosts/guusto-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/guusto-hosts.yml
- group: build
  href: https://artifacts.apis.io/guusto/integrations/guusto-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/guusto-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/guusto/vendors/guusto-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/guusto-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://guusto.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.guusto.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://guusto.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://guusto.com/pricing
- group: other
  title: ''
  type: Leadership
  url: https://guusto.com/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://guusto.com/whats-new
- group: company
  title: ''
  type: Blog
  url: https://blog.guusto.com
- group: start
  title: ''
  type: GettingStarted
  url: https://help.guusto.com/en/collections/9464026-getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.guusto.com/version/openapi.md
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.guusto.com/rss.xml
- group: agent
  href: https://artifacts.apis.io/guusto/agentic-access/guusto-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/guusto-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/guusto/security/guusto-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/guusto-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/guusto/security/guusto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guusto-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/guusto/authentication/guusto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/guusto-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://guusto.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.guusto.com/
- group: commercial
  href: https://artifacts.apis.io/guusto/plans/guusto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/guusto-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/guusto/rate-limits/guusto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/guusto-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/guusto/finops/guusto-finops.yml
  title: ''
  type: FinOps
  url: finops/guusto-finops.yml
created: '2026-07-10'
description: Guusto is an employee recognition and rewards platform that lets teams send digital gifts, run peer-to-peer and top-down recognition programs, and redeem rewards with 60,000+ merchant locations, prepaid Mastercard, and charitable donations. Guusto exposes a REST Gifts API - available on the Premium plan - for programmatically ordering gifts, tracking order status, retrieving workspace and member reward budgets, and pulling recognition activity and manager insight reports. Requests are authenticated with a Bearer API token plus an X-Workspace-id header against production (api.guusto.com) or a demo test environment (api-demo.guusto.io).
finops:
- has_sources: true
  method: generated
  name: Guusto Finops
  primary_unit: ''
  service_category: Human Resources and Recognition
  slug: guusto-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/guusto.png
json_schemas:
- name: Balance
  property_count: 2
  slug: guusto-balance
- name: MemberBalancePage
  property_count: 5
  slug: guusto-member-balance-page
- name: OrderRequest
  property_count: 3
  slug: guusto-order-request
- name: OrderResponse
  property_count: 5
  slug: guusto-order-response
- name: Page
  property_count: 4
  slug: guusto-page
jsonld:
- class_count: 6
  name: Guusto Context
  property_count: 19
  slug: guusto-context
layout: provider
modified: '2026-10-06'
name: Guusto
nav: Providers
network: true
overview: 'Guusto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account Budget API, Order Gift API, and Reports API. Tagged areas include Employee Recognition, Rewards, Gifting, Gift Cards, and Human Resources.


  The Guusto catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Guusto''s developer surface includes support, pricing, changelog, engineering blog, getting-started guide, API reference, authentication, and 26 more developer resources.'
plans:
- name: Guusto Plans Pricing
  plan_count: 4
  slug: guusto-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: Guusto Rate Limits
  slug: guusto-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Guusto API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: guusto-rules
score:
  band: developing
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 19.5
      score: 34.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.34
  coverage:
    artifact_dirs: 29
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 24.5
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 68.6
    developer_ergonomics: 49.4
    discoverability: 85.7
    operational_transparency: 31.0
  previous_composite: 29.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 34.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/guusto/guusto-2026-07-25T220443.png
security:
- kind: authentication
  name: Guusto Authentication
  slug: guusto-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Guusto Domain Security
  slug: guusto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Guusto Trust Center
  slug: guusto-trust-center
  summary_line: SOC 2, PCI DSS
skill_count: 1
skills:
- name: guusto-order-gift
  slug: guusto-order-gift
  url: https://artifacts.apis.io/guusto/skills/guusto-order-gift.md
slug: guusto
tags:
- Employee Recognition
- Rewards
- Gifting
- Gift Cards
- Human Resources
- Rewards and Recognition
- Loyalty & Incentives
website: https://guusto.com
---
