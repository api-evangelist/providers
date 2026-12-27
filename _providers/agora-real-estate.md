---
access_model:
  confidence: high
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The tenant-scoped HTTPS API behind Agora''s client platform and investor portal. Its existence and shape are established from Agora''s own production surface: certificate transparency shows per-tenant h'
  name: Agora Client Platform API
  slug: agora-client-platform-api
- description: Agora's OAuth 2.0 / OpenID Connect authorization server, served on its own domain at auth.agorareal.com and reached by redirect from the Cortex sign-in host (cortex.agorareal.com → auth.agorareal.com/
  name: Agora Authorization Server
  slug: agora-authorization-server
- description: 'The public WordPress REST API (wp-json) of the Agora Real Estate website at websiteapi.agorareal.com: the route index of the site''s content management system, catalogued as one site surface rather tha'
  name: Agora Real Estate Website (WordPress REST)
  slug: websiteapi-agorareal-com-website-wordpress-rest
artifact_total: 12
common:
- group: auth
  href: https://artifacts.apis.io/agora-real-estate/security/agora-real-estate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agora-real-estate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agorareal.com/
- group: company
  title: ''
  type: Blog
  url: https://agorareal.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://agorareal.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agorareal.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agorareal.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://agorareal.com/contact-us/
- group: start
  title: ''
  type: Login
  url: https://demo.portal.agorareal.com/
- group: operate
  title: ''
  type: Roadmap
  url: https://agorareal.com/season-of-innovation/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.agorareal.com/
- group: auth
  href: https://artifacts.apis.io/agora-real-estate/security/agora-real-estate-trust-center.yml
  title: ''
  type: Compliance
  url: security/agora-real-estate-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/agora-real-estate/llms/agora-real-estate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agora-real-estate-llms.txt
- group: agent
  href: https://artifacts.apis.io/agora-real-estate/well-known/agora-real-estate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agora-real-estate-well-known.yml
- group: design
  href: https://artifacts.apis.io/agora-real-estate/conformance/agora-real-estate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agora-real-estate-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/agora-real-estate/plans/agora-real-estate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agora-real-estate-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/agora-real-estate/rate-limits/agora-real-estate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agora-real-estate-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/agora-real-estate/packages/agora-real-estate-packages.yml
  title: ''
  type: Packages
  url: packages/agora-real-estate-packages.yml
- group: operate
  href: https://artifacts.apis.io/agora-real-estate/changelog/agora-real-estate-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agora-real-estate-changelog.yml
- group: design
  href: https://artifacts.apis.io/agora-real-estate/lifecycle/agora-real-estate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agora-real-estate-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/agora-real-estate/authentication/agora-real-estate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agora-real-estate-authentication.yml
- group: auth
  href: https://artifacts.apis.io/agora-real-estate/scopes/agora-real-estate-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/agora-real-estate-scopes.yml
- group: agent
  href: https://artifacts.apis.io/agora-real-estate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/agora-real-estate/compliance/agora-real-estate-compliance.yml
  title: ''
  type: Attestations
  url: compliance/agora-real-estate-compliance.yml
created: '2026-09-12'
description: 'Agora (agorareal.com) is a real estate investment management platform for general partners, syndicators, owners/operators and investment firms, covering fundraising and investor onboarding, an investor portal and investor CRM, digital subscriptions and e-signature, data rooms, cap table and transaction management, distribution waterfall automation, capital calls, ACH and cross-border payments, K-1 and document management, investor reporting, and integrated fund accounting, bookkeeping and tax services. It is sold as a subscription starting at $749/month for the Essential tier, with Pro and Enterprise tiers quoted, and its customer-facing platform is multi-tenant — every client firm gets its own investor portal and client-platform host under agorareal.com. Agora publishes no developer portal and no public reference for that platform API: "API Access" is an Enterprise line item priced separately, and the tenant API answers nothing anonymously. What it does publish anonymously
  is the first-party content API behind its own website, a headless WordPress install whose route index and custom agora/v1 namespace are served in the open, plus a full OAuth 2.0 / OpenID Connect authorization server on its own domain for the new Cortex AI product. Its own release feed schedules an "API + MCP" launch for 22 September 2026.'
image: https://res.cloudinary.com/de1ep59a0/images/v1731398288/logo-primary-blue/logo-primary-blue.png
layout: provider
modified: '2026-09-12'
name: Agora Real Estate
nav: Providers
network: true
overview: 'Agora Real Estate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs. Tagged areas include Real Estate, Investment Management, Private Equity, Fund Administration, and Investor Relations.


  The Agora Real Estate catalog on APIs.io includes 1 Spectral governance ruleset.


  Agora Real Estate''s developer surface includes engineering blog, pricing, support, changelog, authentication, and 18 more developer resources.'
plans:
- name: Agora Real Estate Plans Pricing
  plan_count: 3
  slug: agora-real-estate-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Agora Real Estate Rate Limits
  slug: agora-real-estate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Agora Real Estate API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: agora-real-estate-rules
scopes:
- name: Agora Real Estate Scopes
  scope_count: 4
  slug: agora-real-estate-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.92
      facet: regulatory
      mean: 19.5
      score: 25.6
      weight: 0.15
    base: 33.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.53
  coverage:
    artifact_dirs: 26
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 31.8
    contract_quality: 2.0
    developer_ergonomics: 29.7
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 34.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/agora-real-estate/agora-real-estate-2026-10-11T093136.png
security:
- kind: authentication
  name: Agora Real Estate Authentication
  slug: agora-real-estate-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Agora Real Estate Domain Security
  slug: agora-real-estate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Agora Real Estate Trust Center
  slug: agora-real-estate-trust-center
  summary_line: SOC 2 Type II, SOC 1, ISO 27001:2022, GDPR
skill_count: 2
skills:
- name: pull-agora-content
  slug: agora-real-estate-pull-agora-content
  url: https://artifacts.apis.io/agora-real-estate/skills/agora-real-estate-pull-agora-content.md
- name: track-agora-releases
  slug: agora-real-estate-track-agora-releases
  url: https://artifacts.apis.io/agora-real-estate/skills/agora-real-estate-track-agora-releases.md
slug: agora-real-estate
tags:
- Real Estate
- Investment Management
- Private Equity
- Fund Administration
- Investor Relations
- Capital Raising
- Syndication
- Fund Accounting
- Investor Portal
- CRM
- Payments
- Content Management
- Software-as-a-Service
website: https://agorareal.com/
---
