---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The GrabCAD Print API lets partner and enterprise software drive Stratasys 3D printers and GrabCAD Print workflows programmatically — submitting and managing print jobs, retrieving printer and job sta
  name: GrabCAD Print API
  slug: grabcad-print-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://grabcad.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://grabcad.com/en/software-development-kit
- group: docs
  title: ''
  type: Documentation
  url: https://help.grabcad.com
- group: docs
  title: ''
  type: APIReference
  url: https://print-api.grabcad.com/public/documentation
- group: company
  title: ''
  type: Blog
  url: https://blog.grabcad.com
- group: operate
  title: ''
  type: Support
  url: https://help.grabcad.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GrabCAD
- group: start
  title: ''
  type: SignUp
  url: https://grabcad.com/profile/register
- group: start
  title: ''
  type: Login
  url: https://grabcad.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://grabcad.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grabcad.com/privacy_policy
- group: auth
  href: https://artifacts.apis.io/grabcad/well-known/grabcad-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/grabcad-security.txt
- group: agent
  href: https://artifacts.apis.io/grabcad/well-known/grabcad-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grabcad-well-known.yml
- group: auth
  href: https://artifacts.apis.io/grabcad/security/grabcad-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/grabcad-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/grabcad
- group: auth
  href: https://artifacts.apis.io/grabcad/security/grabcad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grabcad-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/grabcad/authentication/grabcad-authentication.yml
  title: ''
  type: Authentication
  url: authentication/grabcad-authentication.yml
- group: design
  href: https://artifacts.apis.io/grabcad/lifecycle/grabcad-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/grabcad-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/grabcad/llms/grabcad-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grabcad-llms.txt
- group: commercial
  href: https://artifacts.apis.io/grabcad/terms/grabcad-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/grabcad-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/grabcad/privacy/grabcad-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/grabcad-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/grabcad/eligibility/grabcad-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/grabcad-eligibility.yml
created: '2026-07-17'
description: GrabCAD, a Stratasys company, operates a connected additive-manufacturing platform spanning the GrabCAD Community Library of free CAD models, GrabCAD Print and Print Pro for driving Stratasys 3D printers, GrabCAD Shop for shop-floor job management, and the GrabCAD Software Development Kit / Software Partner Program. For developers, GrabCAD exposes the GrabCAD Print API (print-api.grabcad.com) plus a family of SDKs — MTConnect data streaming, a Printer Connectivity SDK for ERP/PLM/MES integration, a PLM SDK, and an FDM printer emulator — that let ISVs and enterprises integrate Stratasys printers and GrabCAD Print into their own manufacturing software ecosystems.
image: https://d1pspl52z5rk07.cloudfront.net/static/favicon.ico
layout: provider
modified: '2026-07-19'
name: GrabCAD
nav: Providers
network: true
overview: 'GrabCAD is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B, 3D Printing, CAD, and Manufacturing.


  GrabCAD''s developer surface includes documentation, API reference, engineering blog, support, signup flow, authentication, and 16 more developer resources.'
random_paper: 28
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 25.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.9
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 26.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grabcad/grabcad-2026-07-25T220149.png
security:
- kind: authentication
  name: GrabCAD Authentication
  slug: grabcad-authentication
  summary_line: account-login · 1 scheme
- kind: domain-security
  name: GrabCAD Domain Security
  slug: grabcad-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: GrabCAD Vulnerability Disclosure
  slug: grabcad-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: grabcad
tags:
- Company
- B2B
- 3D Printing
- CAD
- Manufacturing
- Hardware
- Developer SDK
website: https://grabcad.com
---
