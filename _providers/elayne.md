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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: Elayne Agentic Access
  operation_count: 7
  slug: elayne-agentic-access
  summary_line: 7 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.elayne.com
  baseurl_source: declared
  description: The Dev API from Elayne, for dev.
  name: Elayne Dev API
  slug: elayne-dev-api
- baseURL: https://api.elayne.com
  baseurl_source: declared
  description: The Jobs API from Elayne, for jobs.
  name: Elayne Jobs API
  slug: elayne-jobs-api
- baseURL: https://api.elayne.com
  baseurl_source: declared
  description: The System API from Elayne, for system.
  name: Elayne System API
  slug: elayne-system-api
- baseURL: https://api.elayne.com
  baseurl_source: declared
  description: The Webhooks API from Elayne, for webhooks.
  name: Elayne Webhooks API
  slug: elayne-webhooks-api
artifact_total: 14
common:
- group: build
  href: https://artifacts.apis.io/elayne/integrations/elayne-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/elayne-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/elayne/agentic-access/elayne-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/elayne-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/elayne/plans/elayne-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elayne-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/elayne/rules/elayne-rules.yml
  title: ''
  type: Spectral
  url: rules/elayne-rules.yml
- group: design
  href: https://artifacts.apis.io/elayne/json-ld/elayne-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/elayne-context.jsonld
- group: design
  href: https://artifacts.apis.io/elayne/vocabulary/elayne-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/elayne-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/elayne/data-model/elayne-data-model.yml
  title: ''
  type: DataModel
  url: data-model/elayne-data-model.yml
- group: design
  href: https://artifacts.apis.io/elayne/conventions/elayne-conventions.yml
  title: ''
  type: Conventions
  url: conventions/elayne-conventions.yml
- group: design
  href: https://artifacts.apis.io/elayne/errors/elayne-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/elayne-problem-types.yml
- group: design
  href: https://artifacts.apis.io/elayne/conformance/elayne-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elayne-conformance.yml
- group: other
  href: https://artifacts.apis.io/elayne/overlays/elayne-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/elayne-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/elayne/hosts/elayne-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elayne-hosts.yml
- group: other
  href: https://artifacts.apis.io/elayne/vendors/elayne-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elayne-vendors.yml
- group: auth
  href: https://artifacts.apis.io/elayne/authentication/elayne-authentication.yml
  title: ''
  type: Authentication
  url: authentication/elayne-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.elayne.com/
- group: auth
  href: https://artifacts.apis.io/elayne/security/elayne-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elayne-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.elayne.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.elayne.com/signup
- group: company
  title: ''
  type: Blog
  url: https://www.elayne.com/resources
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.elayne.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.elayne.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/meetelayne
created: '2026-12-15'
description: 'Elayne is an online estate settlement service operated by Ildiko, Inc. (a Delaware corporation doing business as Elayne). It helps executors and families settle an estate after a death: organizing and filing probate paperwork with the court, searching for the decedent''s accounts and assets, generating a personalized after-death checklist, and paying service costs from the estate, with a network of vetted estate attorneys and CPAs for legal and tax work, plus a dedicated offering for attorneys. Backed by Y Combinator. No public developer API or documentation was found on its site.'
image: https://cdn.prod.website-files.com/658f287b217b82dd1d82ba54/6796e716071435268aa31d01_c134ab2f481d13874dda173eef01a4ff_Default%20OG%20Image.png
json_schemas:
- name: HealthResponse
  property_count: 2
  slug: elayne-health-response
- name: JobPayload
  property_count: 8
  slug: elayne-job-payload
- name: JobResponse
  property_count: 7
  slug: elayne-job-response
jsonld:
- class_count: 4
  name: Elayne Context
  property_count: 16
  slug: elayne-context
layout: provider
modified: '2026-12-15'
name: Elayne
nav: Providers
network: true
overview: 'Elayne publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Dev API, Jobs API, System API, and 1 more. Tagged areas include Company, Estate Settlement, Probate, Legal Tech, and Fintech.


  The Elayne catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Elayne''s developer surface includes authentication, pricing, signup flow, engineering blog, and 18 more developer resources.'
plans:
- name: Elayne Plans Pricing
  plan_count: 4
  slug: elayne-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Elayne Rate Limits
  slug: elayne-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Elayne API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: elayne-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.59
  coverage:
    artifact_dirs: 23
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -4.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 67.6
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Elayne Authentication
  slug: elayne-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Elayne Domain Security
  slug: elayne-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: elayne
tags:
- Company
- Estate Settlement
- Probate
- Legal Tech
- Fintech
- Asset Search
- Consumer Services
website: https://www.elayne.com/
---
