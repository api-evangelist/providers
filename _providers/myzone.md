---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Myzone Agentic Access
  operation_count: 41
  slug: myzone-agentic-access
  summary_line: 41 operations · 18 acting
api_count: 1
apis:
- baseURL: https://ext-api.myzone.org
  baseurl_source: declared
  description: The Accounts API from Myzone — 6 operation(s) for accounts.
  name: Myzone Accounts API
  slug: myzone-accounts-api
- baseURL: https://ext-api.myzone.org
  baseurl_source: declared
  description: The Biometrics API from Myzone — 2 operation(s) for biometrics.
  name: Myzone Biometrics API
  slug: myzone-biometrics-api
- baseURL: https://ext-api.myzone.org
  baseurl_source: declared
  description: The Challenges API from Myzone — 2 operation(s) for challenges.
  name: Myzone Challenges API
  slug: myzone-challenges-api
- baseURL: https://ext-api.myzone.org
  baseurl_source: declared
  description: The Classes And Booking API from Myzone — 10 operation(s) for classes and booking.
  name: Myzone Classes And Booking API
  slug: myzone-classes-and-booking-api
- baseURL: https://ext-api.myzone.org
  baseurl_source: declared
  description: The Facilities API from Myzone — 1 operation(s) for facilities.
  name: Myzone Facilities API
  slug: myzone-facilities-api
- baseURL: https://ext-api.myzone.org
  baseurl_source: declared
  description: The Groups API from Myzone — 5 operation(s) for groups.
  name: Myzone Groups API
  slug: myzone-groups-api
- baseURL: https://ext-api.myzone.org
  baseurl_source: declared
  description: The Moves API from Myzone — 2 operation(s) for moves.
  name: Myzone Moves API
  slug: myzone-moves-api
- baseURL: https://ext-api.myzone.org
  baseurl_source: declared
  description: The Reports API from Myzone — 2 operation(s) for reports.
  name: Myzone Reports API
  slug: myzone-reports-api
- baseURL: https://ext-api.myzone.org
  baseurl_source: declared
  description: The Webhooks API from Myzone — 2 operation(s) for webhooks.
  name: Myzone Webhooks API
  slug: myzone-webhooks-api
artifact_total: 18
asyncapis:
- description: ''
  name: Myzone Webhooks
  slug: myzone-webhooks
common:
- group: other
  href: https://artifacts.apis.io/myzone/capabilities/myzone-capability-edges.yml
  title: Myzone Business Capability Map
  type: CapabilityMap
  url: capabilities/myzone-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/myzone/agentic-access/myzone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/myzone-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/myzone/plans/myzone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/myzone-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/myzone/rules/myzone-rules.yml
  title: ''
  type: Spectral
  url: rules/myzone-rules.yml
- group: design
  href: https://artifacts.apis.io/myzone/json-ld/myzone-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/myzone-context.jsonld
- group: design
  href: https://artifacts.apis.io/myzone/vocabulary/myzone-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/myzone-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/myzone/asyncapi/myzone-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/myzone-webhooks.yml
- group: design
  href: https://artifacts.apis.io/myzone/data-model/myzone-data-model.yml
  title: ''
  type: DataModel
  url: data-model/myzone-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.myzone.org/
- group: auth
  href: https://artifacts.apis.io/myzone/authentication/myzone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/myzone-authentication.yml
- group: design
  href: https://artifacts.apis.io/myzone/errors/myzone-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/myzone-problem-types.yml
- group: design
  href: https://artifacts.apis.io/myzone/conformance/myzone-conformance.yml
  title: ''
  type: Conformance
  url: conformance/myzone-conformance.yml
- group: agent
  href: https://artifacts.apis.io/myzone/llms/myzone-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myzone-llms.txt
- group: agent
  href: https://artifacts.apis.io/myzone/well-known/myzone-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/myzone-well-known.yml
- group: other
  href: https://artifacts.apis.io/myzone/hosts/myzone-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myzone-hosts.yml
- group: other
  href: https://artifacts.apis.io/myzone/vendors/myzone-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myzone-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.myzone.org/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.myzone.org/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.myzone.org/media
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.myzone.org/
- group: auth
  href: https://artifacts.apis.io/myzone/scopes/myzone-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/myzone-scopes.yml
- group: auth
  href: https://artifacts.apis.io/myzone/security/myzone-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/myzone-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/myzone/security/myzone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myzone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myzone.org/
- group: company
  title: ''
  type: Blog
  url: https://www.myzone.org/blog
- group: docs
  title: ''
  type: Documentation
  url: https://www.myzone.org/resources/education
- group: operate
  title: ''
  type: Support
  url: https://owner.myzone.org/
coverage:
  checked: '2026-11-16'
  detail: Documentation pages require JavaScript rendering; no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.myzone.org/reference/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Myzone provides motivation technology for fitness operators, offering wearable devices, heart‑rate zone training, and a platform that tracks effort through measurable points (MEPs). Their ecosystem includes an Owners Portal, mobile app, and community features that help gyms increase member retention, visit frequency, and secondary spend. Trusted by over 5,000 facilities worldwide, Myzone aims to turn motivation into measurable business growth for fitness businesses.
jsonld:
- class_count: 48
  name: Myzone Context
  property_count: 130
  slug: myzone-context
layout: provider
modified: '2026-11-16'
name: Myzone
nav: Providers
network: true
overview: 'Myzone publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Accounts API, Biometrics API, Challenges API, and 6 more. Tagged areas include Fitness, Motivation Technology, Wearables, Gym Management, and Software-as-a-Service.


  The Myzone catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Myzone''s developer surface includes authentication, engineering blog, documentation, support, and 23 more developer resources.'
plans:
- name: Myzone Plans Pricing
  plan_count: 3
  slug: myzone-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Myzone API Rules
  rule_count: 52
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 6
  slug: myzone-rules
scopes:
- name: Myzone Scopes
  scope_count: 15
  slug: myzone-scopes
  summary_line: 15 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.91
  coverage:
    artifact_dirs: 25
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 70.5
    developer_ergonomics: 37.2
    discoverability: 71.4
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Myzone Authentication
  slug: myzone-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Myzone Domain Security
  slug: myzone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Myzone Trust Center
  slug: myzone-trust-center
  summary_line: ISO 27001, PCI DSS, GDPR
slug: myzone
tags:
- Fitness
- Motivation Technology
- Wearables
- Gym Management
- Software-as-a-Service
- Company
website: https://myzone.org/
---
