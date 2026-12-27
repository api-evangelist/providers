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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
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
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer portal for Espressif APIs and SDKs.
  name: Espressif Developer Portal
  slug: espressif-developer-portal
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/espressif/authentication/espressif-authentication.yml
  title: ''
  type: Authentication
  url: authentication/espressif-authentication.yml
- group: design
  href: https://artifacts.apis.io/espressif/conformance/espressif-conformance.yml
  title: ''
  type: Conformance
  url: conformance/espressif-conformance.yml
- group: other
  href: https://artifacts.apis.io/espressif/hosts/espressif-hosts.yml
  title: ''
  type: Hosts
  url: hosts/espressif-hosts.yml
- group: other
  href: https://artifacts.apis.io/espressif/vendors/espressif-vendors.yml
  title: ''
  type: Vendors
  url: vendors/espressif-vendors.yml
- group: build
  href: https://artifacts.apis.io/espressif/packages/espressif-packages.yml
  title: ''
  type: Packages
  url: packages/espressif-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.espressif.com/en/content/terms-use
- group: operate
  title: ''
  type: Support
  url: https://www.espressif.com/en/support/services
- group: operate
  title: ''
  type: StatusPage
  url: https://status.espressif.com/status/public
- group: start
  title: ''
  type: SignUp
  url: https://www.espressif.com/en/devcon/register
- group: build
  title: ''
  type: SDKs
  url: https://www.espressif.com/en/sdks/esp-zephyr
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.espressif.com/en/content/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.espressif.com/en/company/newsroom/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/espressif
- group: company
  title: ''
  type: Blog
  url: https://blog.espressif.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.agents.espressif.com/docs/get-started/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://developer.espressif.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.agents.espressif.com/
- group: auth
  href: https://artifacts.apis.io/espressif/security/espressif-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/espressif-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.espressif.com
- group: commercial
  href: https://artifacts.apis.io/espressif/terms/espressif-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/espressif-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/espressif/privacy/espressif-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/espressif-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/espressif/eligibility/espressif-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/espressif-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/espressif/ai-preferences/espressif-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/espressif-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/espressif/data-license/espressif-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/espressif-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/espressif/esp-claw-skills-lab
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/espressif/esp-claw
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/espressif/esp-vision
coverage:
  checked: '2026-10-13'
  detail: Developer portal provides documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://developer.espressif.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-13'
description: Espressif Systems designs and sells wireless system‑on‑chips (SoCs), modules, development kits and related hardware for AIoT applications. It also provides software development kits, cloud services such as ESP RainMaker, and AI solutions for developers and device manufacturers building connected products.
layout: provider
modified: '2026-10-13'
name: Espressif Systems
nav: Providers
network: true
overview: 'Espressif Systems is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SO CS, Modules, Development Kits, IoT, and AIoT.


  Espressif Systems'' developer surface includes authentication, support, signup flow, engineering blog, getting-started guide, documentation, API reference, and 20 more developer resources.'
random_paper: 20
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 31.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.17
  coverage:
    artifact_dirs: 19
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 59.8
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 32.2
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/espressif/espressif-2026-11-03T131623.png
security:
- kind: authentication
  name: Espressif Systems Authentication
  slug: espressif-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Espressif Systems Domain Security
  slug: espressif-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: espressif
tags:
- SO CS
- Modules
- Development Kits
- IoT
- AIoT
- Cloud Platform
- Wireless Connectivity
- SDK
website: https://www.espressif.com
---
