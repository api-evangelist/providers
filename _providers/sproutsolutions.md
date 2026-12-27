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
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 114
  human_in_the_loop: 0
  name: Sprout Solutions Agentic Access
  operation_count: 278
  slug: sproutsolutions-agentic-access
  summary_line: 278 operations · 114 acting
api_count: 2
apis:
- baseURL: https://gateway-sb.sprout.ph
  baseurl_source: declared
  description: The Authorization Service API from Sprout Solutions, for authorization service.
  name: Sprout Solutions Authorization Service API
  slug: sproutsolutions-authorization-service-api
- baseURL: https://gateway-sb.sprout.ph
  baseurl_source: declared
  description: The Full-Access API / Employee Service API from Sprout Solutions, for full-access api / employee service.
  name: Sprout Solutions Full-Access API / Employee Service API
  slug: sproutsolutions-full-access-api-employee-service-api
- baseURL: https://gateway-sb.sprout.ph
  baseurl_source: declared
  description: The Full-Access API / Hr General Service API from Sprout Solutions, for full-access api / hr general service.
  name: Sprout Solutions Full-Access API / Hr General Service API
  slug: sproutsolutions-full-access-api-hr-general-service-api
- baseURL: https://gateway-sb.sprout.ph
  baseurl_source: declared
  description: The Full-Access API / Payroll Service API from Sprout Solutions, for full-access api / payroll service.
  name: Sprout Solutions Full-Access API / Payroll Service API
  slug: sproutsolutions-full-access-api-payroll-service-api
- baseURL: https://gateway-sb.sprout.ph
  baseurl_source: declared
  description: The Full-Access API / Time and Attendance Service API from Sprout Solutions, for full-access api / time and attendance service.
  name: Sprout Solutions Full-Access API / Time and Attendance Service API
  slug: sproutsolutions-full-access-api-time-and-attendance-service-api
- baseURL: https://gateway-sb.sprout.ph
  baseurl_source: declared
  description: The Restricted Access API / Employee Service Developer Gateway API from Sprout Solutions, for restricted access api / employee service developer gateway.
  name: Sprout Solutions Restricted Access API / Employee Service Developer Gateway API
  slug: sproutsolutions-restricted-access-api-employee-service-developer-gateway-api
- baseURL: https://gateway-sb.sprout.ph
  baseurl_source: declared
  description: The Restricted Access API / Hr General Service Developer Gateway API from Sprout Solutions, for restricted access api / hr general service developer gateway.
  name: Sprout Solutions Restricted Access API / Hr General Service Developer Gateway API
  slug: sproutsolutions-restricted-access-api-hr-general-service-developer-gateway-api
- baseURL: https://gateway-sb.sprout.ph
  baseurl_source: declared
  description: The Restricted Access API / Payroll Service Developer Gateway API from Sprout Solutions, for restricted access api / payroll service developer gateway.
  name: Sprout Solutions Restricted Access API / Payroll Service Developer Gateway API
  slug: sproutsolutions-restricted-access-api-payroll-service-developer-gateway-api
- baseURL: https://gateway-sb.sprout.ph
  baseurl_source: declared
  description: The Restricted Access API / Time and Attendance Service Developer Gateway API from Sprout Solutions, for restricted access api / time and attendance service developer gateway.
  name: Sprout Solutions Restricted Access API / Time and Attendance Service Developer Gateway API
  slug: sproutsolutions-restricted-access-api-time-and-attendance-service-developer-gateway-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/sproutsolutions/agentic-access/sproutsolutions-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sproutsolutions-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sproutsolutions/rate-limits/sproutsolutions-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sproutsolutions-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sproutsolutions/plans/sproutsolutions-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sproutsolutions-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sproutsolutions/rules/sproutsolutions-rules.yml
  title: ''
  type: Spectral
  url: rules/sproutsolutions-rules.yml
- group: design
  href: https://artifacts.apis.io/sproutsolutions/vocabulary/sproutsolutions-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sproutsolutions-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sproutsolutions/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sproutsolutions/conventions/sproutsolutions-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sproutsolutions-conventions.yml
- group: start
  href: https://artifacts.apis.io/sproutsolutions/sandbox/sproutsolutions-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sproutsolutions-sandbox.yml
- group: design
  href: https://artifacts.apis.io/sproutsolutions/lifecycle/sproutsolutions-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sproutsolutions-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sproutsolutions/errors/sproutsolutions-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sproutsolutions-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sproutsolutions/conformance/sproutsolutions-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sproutsolutions-conformance.yml
- group: other
  href: https://artifacts.apis.io/sproutsolutions/overlays/sproutsolutions-sprout-api-services-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sproutsolutions-sprout-api-services-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sproutsolutions/llms/sproutsolutions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sproutsolutions-llms.txt
- group: other
  href: https://artifacts.apis.io/sproutsolutions/hosts/sproutsolutions-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sproutsolutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/sproutsolutions/vendors/sproutsolutions-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sproutsolutions-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sproutsolutions/authentication/sproutsolutions-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sproutsolutions-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sproutsolutions/security/sproutsolutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sproutsolutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sprout.ph
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.sprout.ph/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.sprout.ph/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.sprout.ph/developers/getting-started
- group: start
  title: ''
  type: PartnerGettingStarted
  url: https://developers.sprout.ph/partners/getting-started
- group: company
  title: ''
  type: About
  url: https://sprout.ph/about-us
- group: company
  title: ''
  type: News
  url: https://news.sprout.ph/
- group: auth
  title: ''
  type: TrustCenter
  url: https://sprout.ph/trust-center/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sprout.ph/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sprout.ph/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://ph.linkedin.com/company/sprouthrtech
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/SproutHRTech
created: '2026-12-22'
description: Sprout Solutions is a Philippines-based HR technology company, headquartered in Mandaluyong, Metro Manila, offering an AI-enhanced HR, payroll and embedded finance platform that simplifies operations, keeps employers compliant and supports workforce performance. Launched in 2015 with HR and payroll solutions, it has since added products such as Insight, an HR mobile app and Instacash. Through its Sprout Developer Portal and public API documentation it offers developers and partners integration access to HR, payroll and ecosystem data.
image: https://res.cloudinary.com/dkhtxxm8x/image/upload/v1771491512/People-First-AI-1200x628_lnuuqy.jpg
layout: provider
modified: '2026-12-24'
name: Sprout Solutions
nav: Providers
network: true
overview: 'Sprout Solutions publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Authorization Service API, Full-Access API / Employee Service API, Full-Access API / Hr General Service API, and 6 more. Tagged areas include Company, Human Resources, Payroll, Embedded Finance, and Philippines.


  The Sprout Solutions catalog on APIs.io includes 1 Spectral governance ruleset.


  Sprout Solutions'' developer surface includes sandbox, authentication, documentation, getting-started guide, product news, YouTube channel, and 23 more developer resources.'
plans:
- name: Sprout Solutions Plans Pricing
  plan_count: 15
  slug: sproutsolutions-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 13
  name: Sprout Solutions Rate Limits
  slug: sproutsolutions-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Sprout Solutions API Rules
  rule_count: 49
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 6
  slug: sproutsolutions-rules
score:
  band: developing
  composite: 48.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 18.8
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.32
  coverage:
    artifact_dirs: 24
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 49.6
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sprout Solutions Authentication
  slug: sproutsolutions-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Sprout Solutions Domain Security
  slug: sproutsolutions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: file-and-approve-leave
  slug: sproutsolutions-file-and-approve-leave
  url: https://artifacts.apis.io/sproutsolutions/skills/sproutsolutions-file-and-approve-leave.md
- name: manage-external-payroll-adjustments
  slug: sproutsolutions-manage-external-payroll-adjustments
  url: https://artifacts.apis.io/sproutsolutions/skills/sproutsolutions-manage-external-payroll-adjustments.md
- name: push-attendance-logs
  slug: sproutsolutions-push-attendance-logs
  url: https://artifacts.apis.io/sproutsolutions/skills/sproutsolutions-push-attendance-logs.md
- name: read-payroll-results
  slug: sproutsolutions-read-payroll-results
  url: https://artifacts.apis.io/sproutsolutions/skills/sproutsolutions-read-payroll-results.md
- name: sync-employee-directory
  slug: sproutsolutions-sync-employee-directory
  url: https://artifacts.apis.io/sproutsolutions/skills/sproutsolutions-sync-employee-directory.md
slug: sproutsolutions
tags:
- Company
- Human Resources
- Payroll
- Embedded Finance
- Philippines
- Workforce Management
website: https://sprout.ph
---
