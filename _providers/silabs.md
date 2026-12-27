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
    mcp_server: verified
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.silabs.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.silabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.silabs.com/
- group: operate
  title: ''
  type: Support
  url: https://community.silabs.com/s/support-home
- group: company
  title: ''
  type: Blog
  url: https://www.silabs.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SiliconLabs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.silabs.com/about-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.silabs.com/about-us/legal/privacy-notice
- group: auth
  title: ''
  type: Security
  url: https://www.silabs.com/security
- group: auth
  href: https://artifacts.apis.io/silabs/security/silabs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/silabs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/silabs/security/silabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silabs-domain-security.yml
created: '2026-07-17'
description: 'Silicon Labs (Silabs) is a fabless semiconductor company headquartered in Austin, Texas that designs silicon, software, and solutions for a more connected, IoT world. Its portfolio includes wireless connectivity SoCs and modules for Bluetooth, Bluetooth Mesh, Zigbee, Thread, Matter, Z-Wave, Wi-Fi, and proprietary sub-GHz protocols, along with 32-bit microcontrollers, sensors, and timing devices. Developers build on Silicon Labs hardware using the Simplicity Studio IDE, the Simplicity SDK (formerly Gecko SDK), the docs.silabs.com developer documentation, and the Silicon Labs Community. Silicon Labs is a hardware and embedded-software provider rather than a web-API vendor: its public developer surface is embedded C/C++ SDKs, tools, and reference examples on GitHub (github.com/SiliconLabs), not a hosted REST API — so this profile carries identity, developer-portal, and security signals rather than API specifications.'
image: https://www.silabs.com/content/dam/siliconlabs/images/social-thumbnails/homepage-thumbnail.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.silabs.com over HTTP.
  name: Silicon Labs MCP Server
  slug: silabs
modified: '2026-07-21'
name: Silicon Labs
nav: Providers
network: true
overview: 'Silicon Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, IoT, Wireless, and Microcontrollers.


  Silicon Labs'' developer surface includes documentation, support, engineering blog, and 8 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 15.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.57
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 51.7
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/silabs/silabs-2026-09-02T155447.png
security:
- kind: domain-security
  name: Silicon Labs Domain Security
  slug: silabs-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Silicon Labs Vulnerability Disclosure
  slug: silabs-vulnerability-disclosure
  summary_line: no policy recorded
slug: silabs
tags:
- Company
- Semiconductors
- IoT
- Wireless
- Microcontrollers
- Bluetooth
- Zigbee
- Matter
- Embedded
- Developer Tools
website: https://www.silabs.com
---
