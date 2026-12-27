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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.napatech.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.napatech.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.napatech.com/r/Reference-Documentation/ntapi.h
- group: operate
  title: ''
  type: Support
  url: https://www.napatech.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.napatech.com/category/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.napatech.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://forum.napatech.com/terms-of-service/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/napatech
- group: build
  href: https://artifacts.apis.io/napatech/packages/napatech-packages.yml
  title: ''
  type: Packages
  url: packages/napatech-packages.yml
- group: agent
  href: https://artifacts.apis.io/napatech/llms/napatech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/napatech-llms.txt
- group: auth
  href: https://artifacts.apis.io/napatech/security/napatech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/napatech-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/napatech/well-known/napatech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/napatech-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/napatech/terms/napatech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/napatech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/napatech/privacy/napatech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/napatech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/napatech/eligibility/napatech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/napatech-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/napatech/ai-preferences/napatech-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/napatech-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/napatech/data-license/napatech-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/napatech-data-license.yml
created: '2026-07-17'
description: Napatech is a Danish provider of programmable FPGA-based SmartNICs and network-acceleration hardware used for high-speed network monitoring, cybersecurity, and telecom/5G workloads. Its Link-Capture and Link-Inline software, together with the NTAPI/NTPL developer SDK, let applications capture, filter, and process network traffic at line rate with zero packet loss. The developer surface is a C/C++ hardware SDK (NTAPI) plus the NTPL programming language rather than a web/REST API; integrations ship as open-source additions to DPDK, VPP, Open vSwitch, Scapy, and Zeek via the napatech GitHub organization. Surfaced as a portfolio company of Northzone and enriched by the API Evangelist pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/napatech.png
layout: provider
modified: '2026-07-20'
name: Napatech
nav: Providers
network: true
overview: 'Napatech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infra Devtools, Networking, SmartNIC, and FPGA.


  Napatech''s developer surface includes documentation, API reference, support, engineering blog, and 13 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 17.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.72
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 16.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/napatech/napatech-2026-08-07T184626.png
security:
- kind: domain-security
  name: Napatech Domain Security
  slug: napatech-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: napatech
tags:
- Company
- Infra Devtools
- Networking
- SmartNIC
- FPGA
- Network Monitoring
- Cybersecurity
- Packet Capture
- Hardware SDK
website: https://www.napatech.com
---
