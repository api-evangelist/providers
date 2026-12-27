---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://circuithub.com
- group: company
  title: ''
  type: Blog
  url: https://circuithub.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://circuithub.com/pricing
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.circuithub.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.circuithub.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.circuithub.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://circuithub.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://circuithub.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/circuithub
- group: agent
  href: https://artifacts.apis.io/circuithub/well-known/circuithub-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/circuithub-well-known.yml
- group: auth
  href: https://artifacts.apis.io/circuithub/authentication/circuithub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/circuithub-authentication.yml
- group: design
  href: https://artifacts.apis.io/circuithub/conformance/circuithub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/circuithub-conformance.yml
- group: auth
  href: https://artifacts.apis.io/circuithub/security/circuithub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/circuithub-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/circuithub/terms/circuithub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/circuithub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/circuithub/privacy/circuithub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/circuithub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/circuithub/eligibility/circuithub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/circuithub-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/circuithub/ai-preferences/circuithub-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/circuithub-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/circuithub/data-license/circuithub-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/circuithub-data-license.yml
created: '2026-07-17'
description: CircuitHub is an on-demand electronics manufacturing platform that provides rapid, low-cost turnkey PCB (printed circuit board) assembly for hardware and robotics teams. Engineers upload their CAD and BOM files (Altium, EAGLE, KiCAD) to an automated web application that reconciles the bill of materials against 35,000+ stocked common parts, generates an instant quote, previews a virtual build, and manufactures small prototype-to-production batches in the USA — with 81% of full turnkey orders shipping within three days and real-time quality metrics for transparency. CircuitHub has delivered over 1.5 million boards and placed 87 million parts for more than 20,000 engineers. The company operates a web application rather than a public developer API; user authentication is handled through an Auth0-hosted OpenID Connect tenant.
image: https://circuithub.com/favicon.ico
layout: provider
modified: '2026-07-18'
name: CircuitHub
nav: Providers
network: true
overview: 'CircuitHub is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electronics Manufacturing, PCB Assembly, Hardware, and Robotics.


  CircuitHub''s developer surface includes engineering blog, pricing, signup flow, authentication, and 14 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 20.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.19
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 45.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 21.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/circuithub/circuithub-2026-07-25T205415.png
security:
- kind: authentication
  name: CircuitHub Authentication
  slug: circuithub-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: CircuitHub Domain Security
  slug: circuithub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: circuithub
tags:
- Company
- Electronics Manufacturing
- PCB Assembly
- Hardware
- Robotics
- Manufacturing
- Prototyping
- Supply Chain
website: https://circuithub.com
---
