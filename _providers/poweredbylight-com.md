---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 40.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 1
  name: Light Agentic Access
  operation_count: 74
  slug: poweredbylight-com-agentic-access
  summary_line: 74 operations · 36 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.light.dev
  baseurl_source: declared
  description: The Accounts API from Light, for accounts.
  name: Light Accounts API
  slug: poweredbylight-com-accounts-api
- baseURL: https://api.light.dev
  baseurl_source: declared
  description: The Contracts API from Light, for contracts.
  name: Light Contracts API
  slug: poweredbylight-com-contracts-api
- baseURL: https://api.light.dev
  baseurl_source: declared
  description: The Details API from Light, for details.
  name: Light Details API
  slug: poweredbylight-com-details-api
- baseURL: https://api.light.dev
  baseurl_source: declared
  description: The Devices API from Light, for devices.
  name: Light Devices API
  slug: poweredbylight-com-devices-api
- baseURL: https://api.light.dev
  baseurl_source: declared
  description: The Enrollments API from Light, for enrollments.
  name: Light Enrollments API
  slug: poweredbylight-com-enrollments-api
- baseURL: https://api.light.dev
  baseurl_source: declared
  description: The Locations API from Light, for locations.
  name: Light Locations API
  slug: poweredbylight-com-locations-api
- baseURL: https://api.light.dev
  baseurl_source: declared
  description: The Usage Profiles API from Light, for usage profiles.
  name: Light Usage Profiles API
  slug: poweredbylight-com-usage-profiles-api
artifact_total: 26
asyncapis:
- description: ''
  name: Poweredbylight Com Webhooks
  slug: poweredbylight-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/poweredbylight-com/overlays/poweredbylight-com-light-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/poweredbylight-com-light-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/poweredbylight-com/agentic-access/poweredbylight-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/poweredbylight-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/poweredbylight-com/rate-limits/poweredbylight-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/poweredbylight-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/poweredbylight-com/rules/poweredbylight-com-rules.yml
  title: ''
  type: Spectral
  url: rules/poweredbylight-com-rules.yml
- group: design
  href: https://artifacts.apis.io/poweredbylight-com/json-ld/poweredbylight-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/poweredbylight-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/poweredbylight-com/vocabulary/poweredbylight-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/poweredbylight-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/poweredbylight-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/poweredbylight-com/asyncapi/poweredbylight-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/poweredbylight-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/poweredbylight-com/data-model/poweredbylight-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/poweredbylight-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/poweredbylight-com/components/poweredbylight-com-components.yml
  title: ''
  type: Components
  url: components/poweredbylight-com-components.yml
- group: design
  href: https://artifacts.apis.io/poweredbylight-com/conventions/poweredbylight-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/poweredbylight-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/poweredbylight-com/sandbox/poweredbylight-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/poweredbylight-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/poweredbylight-com/security/poweredbylight-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/poweredbylight-com-trust-center.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.light.dev/versioning
- group: design
  href: https://artifacts.apis.io/poweredbylight-com/lifecycle/poweredbylight-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/poweredbylight-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/poweredbylight-com/errors/poweredbylight-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/poweredbylight-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/poweredbylight-com/conformance/poweredbylight-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/poweredbylight-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/poweredbylight-com/llms/poweredbylight-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/poweredbylight-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/poweredbylight-com/well-known/poweredbylight-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/poweredbylight-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/poweredbylight-com/hosts/poweredbylight-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/poweredbylight-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/poweredbylight-com/integrations/poweredbylight-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/poweredbylight-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/poweredbylight-com/vendors/poweredbylight-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/poweredbylight-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.poweredbylight.com/
- group: auth
  href: https://artifacts.apis.io/poweredbylight-com/authentication/poweredbylight-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/poweredbylight-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/poweredbylight-com/security/poweredbylight-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poweredbylight-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.poweredbylight.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.light.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.light.dev/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.light.dev/quickstart
- group: start
  title: ''
  type: Login
  url: https://dashboard.light.dev/login/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/light-technology
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/light-technology/example-app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.poweredbylight.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.poweredbylight.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.poweredbylight.com/press/light-raises-46-million-to-scale-the-power-company-for-embedded-electricity
- group: operate
  title: ''
  type: FAQ
  url: https://www.poweredbylight.com/faqs
- group: company
  title: ''
  type: About
  url: https://www.poweredbylight.com/about
- group: company
  title: ''
  type: Careers
  url: https://www.poweredbylight.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/poweredbylight/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.poweredbylight.com/privacy
created: '2026-12-23'
description: Light is an embedded electricity platform and licensed Retail Electricity Provider that lets solar, proptech, home services and EV companies offer their own branded, white-labeled electricity plans and virtual power plant (VPP) programs without becoming a utility. Partners integrate through a no-code web app, prebuilt embeddable UI (Embedded Flow, Light-Hosted Flow and Application) or the REST Light API, while Light handles regulation, underwriting, billing and collections. Light currently operates in the Texas (ERCOT) market and is backed by Matrix Partners.
image: https://www.poweredbylight.com/opengraph-image.png
json_schemas:
- name: AppAccountResponse
  property_count: 20
  slug: poweredbylight-com-app-account-response
- name: AppAccountWithMetadataResponse
  property_count: 21
  slug: poweredbylight-com-app-account-with-metadata-response
- name: CustomPlanResponse
  property_count: 36
  slug: poweredbylight-com-custom-plan-response
- name: LocationPlan
  property_count: 35
  slug: poweredbylight-com-location-plan
- name: PlanResponse
  property_count: 35
  slug: poweredbylight-com-plan-response
- name: RenewalPlanResponse
  property_count: 36
  slug: poweredbylight-com-renewal-plan-response
jsonld:
- class_count: 120
  name: Poweredbylight Com Context
  property_count: 226
  slug: poweredbylight-com-context
layout: provider
modified: '2026-12-23'
name: Light
nav: Providers
network: true
overview: 'Light publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Accounts API, Contracts API, Details API, and 4 more. Tagged areas include Company, Energy, Electricity, Embedded Finance, and Virtual Power Plants.


  The Light catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Light''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, FAQ, and 34 more developer resources.'
plans:
- name: Light Plans Pricing
  plan_count: 0
  slug: poweredbylight-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: Light Rate Limits
  slug: poweredbylight-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Light API Rules
  rule_count: 54
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 5
  slug: poweredbylight-com-rules
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 13.2
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 42.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.41
  coverage:
    artifact_dirs: 29
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 35.8
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Light Authentication
  slug: poweredbylight-com-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Light Domain Security
  slug: poweredbylight-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Light Trust Center
  slug: poweredbylight-com-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: poweredbylight-com-create-account-and-token
  slug: poweredbylight-com-create-account-and-token
  url: https://artifacts.apis.io/poweredbylight-com/skills/poweredbylight-com-create-account-and-token.md
- name: poweredbylight-com-create-battery-and-view-active-periods
  slug: poweredbylight-com-create-battery-and-view-active-periods
  url: https://artifacts.apis.io/poweredbylight-com/skills/poweredbylight-com-create-battery-and-view-active-periods.md
- name: poweredbylight-com-enroll-user
  slug: poweredbylight-com-enroll-user
  url: https://artifacts.apis.io/poweredbylight-com/skills/poweredbylight-com-enroll-user.md
- name: poweredbylight-com-locations-renewal
  slug: poweredbylight-com-locations-renewal
  url: https://artifacts.apis.io/poweredbylight-com/skills/poweredbylight-com-locations-renewal.md
slug: poweredbylight-com
tags:
- Company
- Energy
- Electricity
- Embedded Finance
- Virtual Power Plants
- Utilities
- White Label
- Clean Energy
website: https://www.poweredbylight.com/
---
