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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/atmosic/security/atmosic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atmosic-domain-security.yml
- group: build
  href: https://artifacts.apis.io/atmosic/packages/atmosic-packages.yml
  title: ''
  type: Packages
  url: packages/atmosic-packages.yml
- group: build
  href: https://artifacts.apis.io/atmosic/packages/atmosic-packages.yml
  title: OpenAir SDK (Zephyr RTOS)
  type: SDKs
  url: packages/atmosic-packages.yml
- group: build
  href: https://artifacts.apis.io/atmosic/cli/atmosic-cli.yml
  title: ''
  type: CLI
  url: cli/atmosic-cli.yml
- group: other
  href: https://artifacts.apis.io/atmosic/grpc/atmosic-atm-isp.proto
  title: atm_isp ISP archive schema
  type: Protobuf
  url: grpc/atmosic-atm-isp.proto
- group: operate
  href: https://artifacts.apis.io/atmosic/changelog/atmosic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/atmosic-changelog.yml
- group: design
  href: https://artifacts.apis.io/atmosic/lifecycle/atmosic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/atmosic-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://github.com/Atmosic/openair/releases
- group: design
  href: https://artifacts.apis.io/atmosic/conformance/atmosic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atmosic-conformance.yml
- group: design
  href: https://artifacts.apis.io/atmosic/errors/atmosic-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/atmosic-error-codes.yml
- group: design
  href: https://artifacts.apis.io/atmosic/conventions/atmosic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/atmosic-conventions.yml
- group: agent
  href: https://artifacts.apis.io/atmosic/llms/atmosic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atmosic-llms.txt
- group: company
  title: ''
  type: Website
  url: https://atmosic.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Atmosic
- group: start
  title: ''
  type: DeveloperPortal
  url: https://atmosic.com/support_developer_kits/
- group: docs
  title: ''
  type: Documentation
  url: https://atmosic.com/public/OpenAir_SDK_doc/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://atmosic.com/public/OpenAir_SDK_doc/getting_started_guide/installation.html
- group: docs
  title: ''
  type: APIReference
  url: https://atmosic.com/public/OpenAir_SDK_doc/at_cmd/at_cmd.html
- group: operate
  title: ''
  type: Support
  url: https://atmosic.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://atmosic.com/news/
- group: start
  title: ''
  type: Login
  url: https://atmosic.com/portal-login/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atmosic.com/legal_privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atmosic.com/legal_sdk-license/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Atmosic/openair
- group: commercial
  href: https://artifacts.apis.io/atmosic/terms/atmosic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atmosic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atmosic/privacy/atmosic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atmosic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atmosic/eligibility/atmosic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atmosic-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/atmosic/data-license/atmosic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atmosic-data-license.yml
created: '2026-08-02'
description: 'Atmosic Technologies is a fabless semiconductor company headquartered in San Jose, California that designs ultra-low-power wireless system-on-chips for the Internet of Things, with the stated goal of radically reducing — and in some deployments eliminating — device dependence on batteries. Its ATM2, ATM3, ATM33/e and ATM34/e families combine Bluetooth LE (plus 802.15.4 for Thread, Matter and Zigbee on the ATM34/e) radios with an Arm Cortex-M33F application processor, Arm TrustZone, cryptographic accelerators, and patented energy-harvesting and controlled wake-up receiver technology. Design wins include Samsung''s SmartTag2 and Google Android TV remote controls. Atmosic ships an EMBEDDED developer surface rather than a public web API: the open-source OpenAir SDK built on the Zephyr RTOS and distributed from the Atmosic GitHub organization as a west manifest, a published AT command set for host control of BLE peripheral, central and GATT roles, an atm_isp protobuf schema describing
  the in-system-programming archive format, desktop programming and RF utilities, DevTools mobile apps, evaluation kits, and an NDA-gated customer portal for the commercial SDK and datasheets.'
image: https://atmosic.com/wp-content/uploads/2025/06/atmosic-logo.svg
layout: provider
modified: '2026-08-02'
name: Atmosic
nav: Providers
network: true
overview: 'Atmosic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Bluetooth Low Energy, Wireless, and Energy Harvesting.


  Atmosic''s developer surface includes CLI, changelog, documentation, getting-started guide, API reference, support, engineering blog, and 21 more developer resources.'
random_paper: 32
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 13.2
      score: 13.0
      weight: 0.15
    base: 38.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.43
  coverage:
    artifact_dirs: 20
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 60.5
    discoverability: 55.4
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 38.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atmosic/atmosic-2026-08-07T161852.png
security:
- kind: domain-security
  name: Atmosic Domain Security
  slug: atmosic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atmosic
tags:
- Company
- Semiconductors
- Bluetooth Low Energy
- Wireless
- Energy Harvesting
- IoT
- Embedded Systems
- System on Chip
- Zephyr RTOS
- Low Power
- Hardware
website: https://atmosic.com/
---
