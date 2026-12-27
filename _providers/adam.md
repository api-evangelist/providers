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
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Adam's AI‑powered CAD assistant platform
  name: Adam API
  slug: adam-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/adam/plans/adam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adam-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://adam.new/compliance
- group: auth
  href: https://artifacts.apis.io/adam/authentication/adam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adam-authentication.yml
- group: design
  href: https://artifacts.apis.io/adam/conformance/adam-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adam-conformance.yml
- group: agent
  href: https://artifacts.apis.io/adam/llms/adam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adam-llms.txt
- group: agent
  href: https://artifacts.apis.io/adam/well-known/adam-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adam-well-known.yml
- group: other
  href: https://artifacts.apis.io/adam/hosts/adam-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adam-hosts.yml
- group: other
  href: https://artifacts.apis.io/adam/vendors/adam-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adam-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://adam.new/security
- group: start
  title: ''
  type: Login
  url: https://adam.new/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://adam.new/changelog
- group: auth
  href: https://artifacts.apis.io/adam/security/adam-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/adam-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/adam/security/adam-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/adam-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/adam/security/adam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adam-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adam.new/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.adam.new/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://adam.new/developers
- group: docs
  title: ''
  type: APIReference
  url: https://docs.adam.new
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.adam.new/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://adam.new/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adam.new/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adam.new/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://adam.new/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.adam.new
coverage:
  checked: '2026-12-07'
  detail: Documentation at https://docs.adam.new is served as HTML without a discoverable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specification.
  evidence:
  - status: 200
    url: https://docs.adam.new
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-06'
description: Adam provides an AI‑powered CAD assistant that integrates with major CAD, PLM and simulation tools to generate, modify and document mechanical designs. It reads drawings, BOMs and specifications, creates 3D geometry from natural‑language prompts, and produces 2D engineering drawings. The platform emphasizes data security with SOC 2 compliance, encryption in transit and at rest, and guarantees that user data is never used to train models. Adam targets mechanical engineers and product development teams seeking to accelerate design iterations and maintain IP protection.
image: https://adam.new/marketing/shared/og/home-r4.png
layout: provider
modified: '2026-12-06'
name: Adam
nav: Providers
network: true
overview: 'Adam is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, CAD, Mechanical Engineering, and Automation.


  Adam''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, pricing, engineering blog, and 17 more developer resources.'
plans:
- name: Adam Plans Pricing
  plan_count: 5
  slug: adam-plans-pricing
random_paper: 3
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 38.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.56
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 64.3
    operational_transparency: 38.1
  previous_composite: 41.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adam/adam-2026-12-08T091000.png
security:
- kind: authentication
  name: Adam Authentication
  slug: adam-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Adam Domain Security
  slug: adam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Adam Vulnerability Disclosure
  slug: adam-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Adam Trust Center
  slug: adam-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: adam
tags:
- Company
- Artificial Intelligence
- CAD
- Mechanical Engineering
- Automation
- Design
website: https://adam.new/
---
