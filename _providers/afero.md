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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Afero Agentic Access
  operation_count: 25
  slug: afero-agentic-access
  summary_line: 25 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.afero.io
  baseurl_source: declared
  description: The OAuth 2.0 token endpoint for the Afero Cloud. A partner authenticates with HTTP Basic using the OAuth Client ID and Client Secret issued in the Afero Profile Editor, posts the end-user credentials
  name: Afero Cloud Authentication API
  slug: authentication-api
- baseURL: https://api.afero.io
  baseurl_source: declared
  description: 'The Afero Cloud Users API returns the profile of the authenticated end-user: the Afero accounts the user can access and the privileges held on each, the sign-in credential and its verification state, '
  name: Afero Cloud Users API
  slug: users-api
- baseURL: https://api.afero.io
  baseurl_source: declared
  description: The Afero Cloud Devices API lists the devices linked to an Afero account and, via the expansions query parameter, returns device state (available, visible, connected, connectable, linked, RSSI, locati
  name: Afero Cloud Devices API
  slug: devices-api
- baseURL: https://api.afero.io
  baseurl_source: declared
  description: 'The Afero Over-the-Air (OTA) Update API lets a partner drive firmware releases from their own CI/CD pipeline instead of the OTA Manager web application. It creates and updates partner firmware types, '
  name: Afero Cloud OTA Firmware API
  slug: ota-api
artifact_total: 17
collections:
- collection_type: open
  name: Afero Cloud Authentication API
  slug: open-afero-authentication-api
- collection_type: open
  name: Afero Cloud Devices API
  slug: open-afero-devices-api
- collection_type: open
  name: Afero Cloud Firmware OTA API
  slug: open-afero-ota-api
- collection_type: open
  name: Afero Cloud Users API
  slug: open-afero-users-api
common:
- group: agent
  href: https://artifacts.apis.io/afero/mcp/afero-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/afero-mcp.yml
- group: agent
  href: https://artifacts.apis.io/afero/agentic-access/afero-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/afero-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/afero/security/afero-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/afero-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/afero/security/afero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/afero-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/afero/authentication/afero-authentication.yml
  title: ''
  type: Authentication
  url: authentication/afero-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.afero.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://afero-docs.readthedocs.io/en/latest/
- group: docs
  title: ''
  type: Documentation
  url: https://afero-docs.readthedocs.io/en/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://afero-docs.readthedocs.io/en/latest/CloudAPIs/
- group: start
  title: ''
  type: GettingStarted
  url: https://afero-docs.readthedocs.io/en/latest/Tutorials/
- group: start
  title: ''
  type: Console
  url: https://console.afero.io/
- group: start
  title: ''
  type: Login
  url: https://console.afero.io/
- group: operate
  title: ''
  type: Support
  url: https://www.afero.io/html/home/contact-afero.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aferodeveloper
- group: company
  title: ''
  type: Blog
  url: https://www.afero.io/html/home/news.html
- group: other
  title: ''
  type: WhitePapers
  url: https://www.afero.io/html/home/whitepapers.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.afero.io/tos/developer/v1/developer.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.afero.io/html/home/privacy.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/afero
- group: build
  href: https://artifacts.apis.io/afero/packages/afero-packages.yml
  title: ''
  type: Packages
  url: packages/afero-packages.yml
- group: build
  href: https://artifacts.apis.io/afero/packages/afero-packages.yml
  title: ''
  type: SDKs
  url: packages/afero-packages.yml
- group: agent
  href: https://artifacts.apis.io/afero/well-known/afero-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/afero-well-known.yml
- group: auth
  href: https://artifacts.apis.io/afero/well-known/afero-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/afero-security.txt
- group: agent
  href: https://artifacts.apis.io/afero/llms/afero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/afero-llms.txt
- group: design
  href: https://artifacts.apis.io/afero/conventions/afero-conventions.yml
  title: ''
  type: Conventions
  url: conventions/afero-conventions.yml
- group: design
  href: https://artifacts.apis.io/afero/errors/afero-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/afero-problem-types.yml
- group: design
  href: https://artifacts.apis.io/afero/lifecycle/afero-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/afero-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/afero/changelog/afero-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/afero-changelog.yml
- group: design
  href: https://artifacts.apis.io/afero/conformance/afero-conformance.yml
  title: ''
  type: Conformance
  url: conformance/afero-conformance.yml
- group: design
  href: https://artifacts.apis.io/afero/data-model/afero-data-model.yml
  title: ''
  type: DataModel
  url: data-model/afero-data-model.yml
- group: agent
  href: https://artifacts.apis.io/afero/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://afero.io/html/home/VDP.html
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://afero-docs.readthedocs.io/en/latest/RelNotes/
- group: other
  href: https://artifacts.apis.io/afero/overlays/afero-cloud-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/afero-cloud-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/afero/terms/afero-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/afero-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/afero/privacy/afero-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/afero-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/afero/eligibility/afero-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/afero-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/afero/data-license/afero-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/afero-data-license.yml
created: '2026-08-02'
description: 'Afero, Inc. is a Los Altos, California IoT platform company founded in 2014 by Joe Britt and Shin Matsumura. Afero ships an end-to-end connected-product stack: ASR secure radio modules with a hardware root of trust and an embedded Hardware Security Module, the afLib MCU libraries and Secure Linux Device SDK for firmware, a Bluetooth Low Energy and Wi-Fi onboarding path, the Afero Profile Editor low-code device-modeling tool, Java (Android) and Swift (iOS) mobile SDKs with a Softhub, and the Afero Cloud — a RESTful API at api.afero.io that lists accounts and devices, reports real-time device state, executes attribute read and write actions on connected devices, and drives the over-the-air firmware pipeline. Afero has raised $73.2M from investors including Samsung Catalyst Fund and Crosspoint Capital Partners and reports millions of deployed devices across 200+ product categories in consumer, enterprise and industrial markets.'
image: https://cdn.afero.io/social/afero_logo_114x114.png
layout: provider
modified: '2026-08-02'
name: Afero
nav: Providers
network: true
overview: 'Afero publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Cloud Authentication API, Cloud Users API, Cloud Devices API, and 1 more. Tagged areas include Company, IoT, IoT Platform, Connected Devices, and Device Management.


  The Afero catalog on APIs.io includes 1 Spectral governance ruleset.


  Afero''s developer surface includes authentication, documentation, API reference, getting-started guide, developer console, support, engineering blog, and 31 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Afero API Rules
  rule_count: 73
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 7
  slug: afero-rules
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 13.2
      score: 27.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.89
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 17.3
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 39.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 27.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/afero/afero-2026-08-07T161019.png
security:
- kind: authentication
  name: Afero Authentication
  slug: afero-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Afero Domain Security
  slug: afero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Afero Vulnerability Disclosure
  slug: afero-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: Audit the firmware inventory of an Afero device type
  slug: afero-audit-firmware-fleet
  url: https://artifacts.apis.io/afero/skills/afero-audit-firmware-fleet.md
- name: Control an Afero device by writing an attribute
  slug: afero-control-a-device
  url: https://artifacts.apis.io/afero/skills/afero-control-a-device.md
- name: Publish a firmware image and push it over the air
  slug: afero-publish-firmware-ota
  url: https://artifacts.apis.io/afero/skills/afero-publish-firmware-ota.md
- name: Read the state of the devices on an Afero account
  slug: afero-read-device-state
  url: https://artifacts.apis.io/afero/skills/afero-read-device-state.md
slug: afero
tags:
- Company
- IoT
- IoT Platform
- Connected Devices
- Device Management
- Firmware
- Over-the-Air Updates
- Bluetooth Low Energy
- Embedded Security
- Hardware
website: https://www.afero.io/
---
