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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/kigen/security/kigen-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kigen-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kigen/well-known/kigen-security.txt
  title: ''
  type: Security
  url: well-known/kigen-security.txt
- group: company
  title: ''
  type: Website
  url: https://kigen.com/
- group: company
  title: ''
  type: About
  url: https://kigen.com/about/
- group: other
  title: ''
  type: Products
  url: https://kigen.com/products/
- group: company
  title: ''
  type: Blog
  url: https://kigen.com/blog/
- group: other
  title: ''
  type: Resources
  url: https://kigen.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://kigen.com/contact/
- group: auth
  href: https://artifacts.apis.io/kigen/well-known/kigen-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kigen-security.txt
- group: agent
  href: https://artifacts.apis.io/kigen/well-known/kigen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kigen-well-known.yml
- group: agent
  href: https://artifacts.apis.io/kigen/llms/kigen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kigen-llms.txt
- group: auth
  href: https://artifacts.apis.io/kigen/security/kigen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kigen-domain-security.yml
created: '2026-07-17'
description: Kigen is a security-focused eSIM and iSIM technology company, spun out of Arm in 2020 and headquartered in Cambridge, UK, backed by SoftBank. Kigen builds GSMA-compliant SIM operating systems, integrated SIM (iSIM) and embedded SIM (eSIM) technology, remote SIM provisioning (RSP), and In-Factory Profile Provisioning (IFPP), together with lifecycle and over-the-air (OTA) management for connected and IoT devices. Its eUICC security, SIM OS, and provisioning platform serve mobile network operators, device manufacturers, OEMs and ODMs, IoT service providers, and enterprises building connected products, enabling secure cellular connectivity at scale across the device lifecycle. This profile was surfaced as a portfolio company of SoftBank Vision Fund and enriched by the API Evangelist pipeline from Kigen's public web surface.
image: https://kigen.com/wp-content/uploads/2021/03/kigen-logo.png
layout: provider
modified: '2026-07-19'
name: Kigen
nav: Providers
network: true
overview: 'Kigen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontier Tech, eSIM, iSIM, and SIM OS.


  Kigen''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.06
      facet: regulatory
      mean: 20.4
      score: 13.3
      weight: 0.15
    base: 7.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.65
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kigen/kigen-2026-07-25T223726.png
security:
- kind: domain-security
  name: Kigen Domain Security
  slug: kigen-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Kigen Vulnerability Disclosure
  slug: kigen-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kigen
tags:
- Company
- Frontier Tech
- eSIM
- iSIM
- SIM OS
- Remote SIM Provisioning
- IoT Connectivity
- eUICC Security
- GSMA
- Cellular Connectivity
website: https://kigen.com/
---
