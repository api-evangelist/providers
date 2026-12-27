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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://resources.gridpoint.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.gridpoint.com/
- group: docs
  title: ''
  type: Documentation
  url: https://knowledge.gridpoint.com/
- group: operate
  title: ''
  type: Support
  url: https://www.gridpoint.com/contact-us/
- group: operate
  title: ''
  type: HelpCenter
  url: https://knowledge.gridpoint.com/
- group: company
  title: ''
  type: Blog
  url: https://resources.gridpoint.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.gridpoint.com/get-started/
- group: start
  title: ''
  type: Login
  url: https://ems.gridpoint.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gridpoint.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gridpoint.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gridpoint-com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gridpoint.com/
- group: agent
  href: https://artifacts.apis.io/gridpoint/well-known/gridpoint-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gridpoint-well-known.yml
- group: auth
  href: https://artifacts.apis.io/gridpoint/authentication/gridpoint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gridpoint-authentication.yml
- group: other
  href: https://artifacts.apis.io/gridpoint/well-known/gridpoint-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/gridpoint-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/gridpoint/scopes/gridpoint-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gridpoint-scopes.yml
- group: build
  href: https://artifacts.apis.io/gridpoint/packages/gridpoint-packages.yml
  title: ''
  type: Packages
  url: packages/gridpoint-packages.yml
- group: design
  href: https://artifacts.apis.io/gridpoint/lifecycle/gridpoint-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gridpoint-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gridpoint/conformance/gridpoint-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gridpoint-conformance.yml
- group: auth
  href: https://artifacts.apis.io/gridpoint/security/gridpoint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gridpoint-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/gridpoint/plans/gridpoint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gridpoint-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gridpoint/rate-limits/gridpoint-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gridpoint-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/gridpoint/llms/gridpoint-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gridpoint-llms.txt
- group: commercial
  href: https://artifacts.apis.io/gridpoint/terms/gridpoint-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gridpoint-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gridpoint/privacy/gridpoint-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gridpoint-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gridpoint/eligibility/gridpoint-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gridpoint-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gridpoint/ai-preferences/gridpoint-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gridpoint-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gridpoint/data-license/gridpoint-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gridpoint-data-license.yml
coverage:
  checked: '2026-08-22'
  detail: GridPoint has no developer surface at all — developer/docs/api.gridpoint.com do not resolve and knowledge.gridpoint.com is hardware troubleshooting — yet its own ORY Hydra authorization server anonymously advertises the client_credentials grant plus ROLE_PARTNER_* and ROLE_SYSTEM scopes, so the API exists and is reachable only by an authenticated customer or commissioning partner.
  evidence:
  - status: 200
    url: https://hydra.gridpoint.com/.well-known/openid-configuration
  - status: 200
    url: https://ems.gridpoint.com/login
  - status: 404
    url: https://www.gridpoint.com/llms.txt
  - status: 404
    url: https://ems.gridpoint.com/openapi.json
  reason: customer-only-docs
  state: gated
created: '2026-08-22'
description: GridPoint is a Reston, Virginia clean-technology company, founded in 2003, that builds energy management and sustainability systems for commercial buildings, enterprises and government agencies. It combines its own edge hardware — EC2000 and Edge controllers, submeters, thermostats, lighting control panels and BACnet/Modbus gateways — with the cloud-based GridPoint Energy Manager analytics platform, delivering HVAC and lighting automation, equipment-level submetering, refrigeration monitoring, demand management, grid services and carbon/sustainability reporting for multi-site portfolios in retail, convenience, restaurant, automotive and public-sector estates. GridPoint sells the platform as a subscription service and integrates with existing building assets rather than requiring a rip-and-replace. It operates a customer application, a partner commissioning channel and a public knowledge base, but publishes no developer portal, no API reference and no machine-readable API contract;
  the only machine-readable artifacts it serves anonymously are the OpenID Connect discovery and JWKS documents of its own authorization server.
image: https://icon.horse/icon/gridpoint.com
layout: provider
modified: '2026-10-06'
name: GridPoint
nav: Providers
network: true
overview: 'GridPoint is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Energy Management, Buildings, and Building Automation.


  GridPoint''s developer surface includes documentation, support, engineering blog, signup flow, authentication, and 23 more developer resources.'
plans:
- name: GridPoint Plans Pricing
  plan_count: 0
  slug: gridpoint-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: GridPoint Rate Limits
  slug: gridpoint-rate-limits
scopes:
- name: GridPoint Scopes
  scope_count: 16
  slug: gridpoint-scopes
  summary_line: 16 scopes · authorizationCode/clientCredentials/implicit
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.85
      facet: regulatory
      mean: 13.2
      score: 25.5
      weight: 0.15
    base: 24.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.14
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 26.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gridpoint/gridpoint-2026-09-02T145632.png
security:
- kind: authentication
  name: GridPoint Authentication
  slug: gridpoint-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: GridPoint Domain Security
  slug: gridpoint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gridpoint
tags:
- Company
- Energy
- Energy Management
- Buildings
- Building Automation
- Sustainability
- IoT
- Demand Response
- Facilities
- Analytics
website: https://www.gridpoint.com/
---
