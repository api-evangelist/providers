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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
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
    openapi_examples: verified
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
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Ambassador Agentic Access
  operation_count: 31
  slug: getambassador-com-agentic-access
  summary_line: 31 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.getambassador.com/api/v2
  baseurl_source: declared
  description: The Json API from Ambassador, for json.
  name: Ambassador JSON API
  slug: getambassador-com-json-api
- baseURL: https://api.getambassador.com/api/v2
  baseurl_source: declared
  description: The Oauth API from Ambassador, for oauth.
  name: Ambassador OAuth API
  slug: getambassador-com-oauth-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/getambassador-com/agentic-access/getambassador-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getambassador-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/getambassador-com/rate-limits/getambassador-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getambassador-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getambassador-com/plans/getambassador-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getambassador-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getambassador-com/rules/getambassador-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getambassador-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/getambassador-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getambassador-com/components/getambassador-com-components.yml
  title: ''
  type: Components
  url: components/getambassador-com-components.yml
- group: design
  href: https://artifacts.apis.io/getambassador-com/conventions/getambassador-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getambassador-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/getambassador-com/sandbox/getambassador-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/getambassador-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/getambassador-com/authentication/getambassador-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getambassador-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/getambassador-com/lifecycle/getambassador-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/getambassador-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getambassador-com/lifecycle/getambassador-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getambassador-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getambassador-com/errors/getambassador-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getambassador-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getambassador-com/conformance/getambassador-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getambassador-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/getambassador-com/overlays/getambassador-com-v3-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getambassador-com-v3-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/getambassador-com/llms/getambassador-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getambassador-com-llms.txt
- group: other
  href: https://artifacts.apis.io/getambassador-com/hosts/getambassador-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getambassador-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/getambassador-com/integrations/getambassador-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/getambassador-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/getambassador-com/vendors/getambassador-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getambassador-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/getambassador-com/packages/getambassador-com-packages.yml
  title: ''
  type: Packages
  url: packages/getambassador-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/getambassador-com/security/getambassador-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getambassador-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getambassador.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getambassador.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getambassador.com/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getambassador.com/reference
- group: build
  title: ''
  type: SDKs
  url: https://docs.getambassador.com/docs/libraries
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/restless-star-795814/workspace/ambassador-open-v3-api/collection/47429827-dab3c2bd-8d53-4257-97f8-e8d584154db5
- group: operate
  title: ''
  type: HelpCenter
  url: https://knowledgebase.getambassador.com/
- group: operate
  title: ''
  type: Support
  url: https://learn.getambassador.com/
- group: company
  title: ''
  type: Blog
  url: https://getambassador.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://getambassador.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://admin2.getambassador.com/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getambassador.com/
- group: auth
  title: ''
  type: Security
  url: https://getambassador.com/security/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.getambassador.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getambassador.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getambassador.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getambassador
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getambassador
created: '2026-12-16'
description: Ambassador (Ambassador Software, getambassador.com) is a Techstars-backed referral marketing and customer lifecycle platform. It describes itself as "the customer lifecycle operating system", helping businesses run referral, affiliate, partner and ambassador programs, track referrals and measure ROI. Its developer documentation covers a REST API (api.getambassador.com) for ambassadors, groups, orders, share tracking and referral attribution, a JavaScript API, embeddable snippets and e-commerce integrations.
image: https://getambassador.com/hubfs/home.jpg
layout: provider
modified: '2026-12-16'
name: Ambassador
nav: Providers
network: true
overview: 'Ambassador publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: JSON API and OAuth API. Tagged areas include Company, Referral Marketing, Affiliate Marketing, Customer Loyalty, and Marketing Automation.


  The Ambassador catalog on APIs.io includes 1 Spectral governance ruleset.


  Ambassador''s developer surface includes sandbox, authentication, documentation, getting-started guide, API reference, support, engineering blog, and 31 more developer resources.'
plans:
- name: Ambassador Plans Pricing
  plan_count: 2
  slug: getambassador-com-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 6
  name: Ambassador Rate Limits
  slug: getambassador-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Ambassador API Rules
  rule_count: 29
  severity_counts:
    error: 22
    hint: 0
    info: 1
    warn: 6
  slug: getambassador-com-rules
score:
  band: strong
  composite: 61.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.62
  coverage:
    artifact_dirs: 25
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.1
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 59.2
    developer_ergonomics: 66.9
    discoverability: 73.2
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ambassador Authentication
  slug: getambassador-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Ambassador Domain Security
  slug: getambassador-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: manage-ambassadors
  slug: getambassador-com-manage-ambassadors
  url: https://artifacts.apis.io/getambassador-com/skills/getambassador-com-manage-ambassadors.md
- name: record-referral-order
  slug: getambassador-com-record-referral-order
  url: https://artifacts.apis.io/getambassador-com/skills/getambassador-com-record-referral-order.md
- name: run-journeys
  slug: getambassador-com-run-journeys
  url: https://artifacts.apis.io/getambassador-com/skills/getambassador-com-run-journeys.md
slug: getambassador-com
tags:
- Company
- Referral Marketing
- Affiliate Marketing
- Customer Loyalty
- Marketing Automation
- Software-as-a-Service
website: https://getambassador.com/
---
