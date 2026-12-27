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
    error_semantics: documented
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
  score: 25.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for the Verkada Command platform - cameras and footage, access control, sensors, alarms, guest management, Helix video tagging, and audit logs. Scoped API key + short-lived token auth; region
  name: Verkada Command API
  slug: verkada-command-api
artifact_total: 13
asyncapis:
- description: ''
  name: Verkada Webhooks
  slug: verkada-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/verkada/plans/verkada-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/verkada-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://verkada.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.verkada.com
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.verkada.com/reference/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.verkada.com/reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://apidocs.verkada.com/reference/quick-start-guide
- group: operate
  title: ''
  type: Support
  url: https://www.verkada.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.verkada.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/verkada
- group: commercial
  title: ''
  type: Pricing
  url: https://www.verkada.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.verkada.com/demo/
- group: start
  title: ''
  type: Login
  url: https://command.verkada.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.verkada.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.verkada.com/privacy/privacy-policy/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/verkada-api/workspace/verkada-api-public-workspace
- group: operate
  title: ''
  type: StatusPage
  url: https://status.verkada.com
- group: operate
  title: ''
  type: Deprecation
  url: https://apidocs.verkada.com/reference/using-legacy-api-keys
- group: auth
  title: ''
  type: Security
  url: https://www.verkada.com/security/
- group: auth
  href: https://artifacts.apis.io/verkada/security/verkada-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/verkada-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.verkada.com/
- group: operate
  href: https://artifacts.apis.io/verkada/changelog/verkada-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/verkada-changelog.yml
- group: auth
  href: https://artifacts.apis.io/verkada/authentication/verkada-authentication.yml
  title: ''
  type: Authentication
  url: authentication/verkada-authentication.yml
- group: design
  href: https://artifacts.apis.io/verkada/conventions/verkada-conventions.yml
  title: ''
  type: Conventions
  url: conventions/verkada-conventions.yml
- group: design
  href: https://artifacts.apis.io/verkada/lifecycle/verkada-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/verkada-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/verkada/errors/verkada-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/verkada-problem-types.yml
- group: design
  href: https://artifacts.apis.io/verkada/asyncapi/verkada-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/verkada-webhooks.yml
- group: design
  href: https://artifacts.apis.io/verkada/conformance/verkada-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verkada-conformance.yml
- group: agent
  href: https://artifacts.apis.io/verkada/mcp/verkada-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/verkada-mcp.yml
- group: agent
  href: https://artifacts.apis.io/verkada/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/verkada/llms/verkada-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verkada-llms.txt
- group: agent
  href: https://artifacts.apis.io/verkada/well-known/verkada-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verkada-well-known.yml
- group: build
  href: https://artifacts.apis.io/verkada/packages/verkada-packages.yml
  title: ''
  type: Packages
  url: packages/verkada-packages.yml
- group: design
  href: https://artifacts.apis.io/verkada/data-model/verkada-data-model.yml
  title: ''
  type: DataModel
  url: data-model/verkada-data-model.yml
- group: operate
  href: https://artifacts.apis.io/verkada/rate-limits/verkada-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/verkada-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/verkada/security/verkada-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verkada-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/verkada/security/verkada-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/verkada-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/verkada/terms/verkada-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/verkada-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/verkada/privacy/verkada-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/verkada-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/verkada/deprecation/verkada-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/verkada-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/verkada/eligibility/verkada-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/verkada-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/verkada/ai-preferences/verkada-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/verkada-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/verkada/data-license/verkada-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/verkada-data-license.yml
created: '2026-07-17'
description: Verkada is a cloud-managed physical security company whose platform spans security cameras, access control, environmental and air-quality sensors, alarms, intercoms, visitor/guest management, and workplace safety, all administered through Verkada Command. Its public Command API is a REST interface (JSON over HTTPS, standard HTTP status codes) that lets developers programmatically manage cameras and footage, access-control users, doors, credentials and schedules, sensor and alarm data, guest events, Helix video tagging, and organization audit logs. Authentication uses a scoped API Key that mints short-lived 30-minute tokens (x-verkada-auth), with region-specific hosts for the United States, Europe, Australia, and GovCloud, plus HMAC-signed event webhooks for cameras, access, alarms, and guest.
finops:
- has_sources: true
  method: derived
  name: Verkada Finops
  primary_unit: site
  service_category: ''
  slug: verkada-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/verkada.png
layout: provider
modified: '2026-07-21'
name: Verkada
nav: Providers
network: true
overview: 'Verkada is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Physical Security, Video Surveillance, and Access Control.


  The Verkada catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Verkada''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 35 more developer resources.'
plans:
- name: Verkada Plans Pricing
  plan_count: 12
  slug: verkada-plans-pricing
- name: Verkada Price Estimates
  plan_count: 0
  slug: verkada-price-estimates
random_paper: 14
rate_limits:
- limit_count: 1
  name: Verkada Rate Limits
  slug: verkada-rate-limits
score:
  band: strong
  composite: 62.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 59.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.01
  coverage:
    artifact_dirs: 31
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 81.0
  previous_composite: 62.0
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/verkada/verkada-2026-08-17T082733.png
security:
- kind: authentication
  name: Verkada Authentication
  slug: verkada-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Verkada Domain Security
  slug: verkada-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Verkada Vulnerability Disclosure
  slug: verkada-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Verkada Trust Center
  slug: verkada-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: Authenticate and read Verkada camera data
  slug: verkada-authenticate-and-read-cameras
  url: https://artifacts.apis.io/verkada/skills/verkada-authenticate-and-read-cameras.md
- name: Consume and verify Verkada webhooks
  slug: verkada-consume-webhooks
  url: https://artifacts.apis.io/verkada/skills/verkada-consume-webhooks.md
- name: Provision a Verkada access user and grant door access
  slug: verkada-provision-access-user
  url: https://artifacts.apis.io/verkada/skills/verkada-provision-access-user.md
slug: verkada
tags:
- Company
- Security
- Physical Security
- Video Surveillance
- Access Control
- Camera
- Sensors
- Alarms
- IoT
- Cloud
- Webhook
- Building Management
website: https://verkada.com
---
