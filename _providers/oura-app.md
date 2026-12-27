---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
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
    dynamic_client_registration: true
    error_semantics: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: Oura App Agentic Access
  operation_count: 14
  slug: oura-app-agentic-access
  summary_line: 14 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Oura Web API provides access to personal health data.
  name: Oura Web API
  slug: oura-web-api
- baseURL: https://cloud.ouraring.com
  baseurl_source: declared
  description: The Account API from Oura App, for account.
  name: Oura App Account API
  slug: oura-app-account-api
- baseURL: https://cloud.ouraring.com
  baseurl_source: declared
  description: The Auth Cookie API from Oura App, for auth cookie.
  name: Oura App Auth Cookie API
  slug: oura-app-auth-cookie-api
- baseURL: https://cloud.ouraring.com
  baseurl_source: declared
  description: The Auth Flow API from Oura App, for auth flow.
  name: Oura App Auth Flow API
  slug: oura-app-auth-flow-api
- baseURL: https://cloud.ouraring.com
  baseurl_source: declared
  description: The Me API from Oura App, for me.
  name: Oura App Me API
  slug: oura-app-me-api
- baseURL: https://cloud.ouraring.com
  baseurl_source: declared
  description: The Xsrf API from Oura App, for xsrf.
  name: Oura App Xsrf API
  slug: oura-app-xsrf-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/oura-app/agentic-access/oura-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oura-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/oura-app/rules/oura-app-rules.yml
  title: ''
  type: Spectral
  url: rules/oura-app-rules.yml
- group: design
  href: https://artifacts.apis.io/oura-app/json-ld/oura-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oura-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/oura-app/vocabulary/oura-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oura-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/oura-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/oura-app/data-model/oura-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oura-app-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://ouraring.com/trust-center
- group: design
  href: https://artifacts.apis.io/oura-app/errors/oura-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oura-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oura-app/conformance/oura-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oura-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oura-app/well-known/oura-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oura-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/oura-app/hosts/oura-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oura-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/oura-app/vendors/oura-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oura-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ouraring.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.ouraring.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ouraring.com/
- group: auth
  title: ''
  type: Security
  url: https://ouraring.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ouraring.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://ouraring.com/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://ouraring.com/leadership
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ouraring.com/signin?callbackUrl=%2Fapplications
- group: company
  title: ''
  type: Blog
  url: https://ouraring.com/blog/how-oura-measures-sleep-and-validates-accuracy/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ouraring.com/
- group: docs
  title: ''
  type: APIReference
  url: https://cloud.ouraring.com/v2/docs
- group: auth
  href: https://artifacts.apis.io/oura-app/security/oura-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/oura-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/oura-app/security/oura-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oura-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oura-app/security/oura-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oura-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ouraring.com
created: '2026-12-14'
description: Oura Health Oy develops the Oura Ring, a smart wearable that tracks sleep, activity, heart rate, and readiness metrics. The Oura App aggregates data from the ring, providing personalized insights, health trends, and guidance to improve sleep quality, stress management, and overall wellness. The platform offers a subscription service for deeper analytics and integrates with iOS and Android devices, supporting health data export and third‑party app connections.
image: https://ouraring.com/assets/icons/opengraph-400x400.png
jsonld:
- class_count: 20
  name: Oura App Context
  property_count: 34
  slug: oura-app-context
layout: provider
modified: '2026-12-14'
name: Oura App
nav: Providers
network: true
overview: 'Oura App publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Auth Cookie API, Auth Flow API, and 3 more. Tagged areas include Fitness, Heart Health, and Women''s Health.


  The Oura App catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Oura App''s developer surface includes support, engineering blog, documentation, API reference, and 23 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Oura App API Rules
  rule_count: 43
  severity_counts:
    error: 34
    hint: 0
    info: 3
    warn: 6
  slug: oura-app-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 12.1
      score: 31.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.35
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 58.2
    developer_ergonomics: 34.3
    discoverability: 60.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Oura App Domain Security
  slug: oura-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Oura App Vulnerability Disclosure
  slug: oura-app-vulnerability-disclosure
  summary_line: Intigriti
- kind: trust-center
  name: Oura App Trust Center
  slug: oura-app-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 1
skills:
- name: oura-app-login-and-fetch-profile
  slug: oura-app-login-and-fetch-profile
  url: https://artifacts.apis.io/oura-app/skills/oura-app-login-and-fetch-profile.md
slug: oura-app
tags:
- Fitness
- Heart Health
- Women's Health
website: https://ouraring.com
---
