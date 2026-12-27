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
- group: auth
  href: https://artifacts.apis.io/lightcyber/security/lightcyber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightcyber-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.archive.org/
- group: company
  title: Palo Alto Networks Completes Acquisition of LightCyber (February 28, 2017)
  type: Press
  url: https://web.archive.org/web/20170317203140/http://lightcyber.com/palo-alto-networks-completes-acquisition-of-lightcyber/
- group: company
  title: LightCyber website (Internet Archive snapshot, March 2017)
  type: About
  url: https://web.archive.org/web/20170303200451/http://lightcyber.com/
- group: other
  title: Palo Alto Networks (acquirer)
  type: Product
  url: https://www.paloaltonetworks.com/
created: '2026-07-17'
description: LightCyber was an Israeli-American cybersecurity company that pioneered a category it called Behavioral Attack Detection — using behavior-based profiling of network traffic and endpoint activity, rather than malware signatures or technical artifacts, to detect attackers already operating inside an enterprise network. Its LightCyber Magna platform shipped as a set of appliances and services (Magna Detector, Magna Probe, Magna Master, Magna Pathfinder, and the Magna Cloud Expert System) and was positioned for user and entity behavior analytics (UEBA), network traffic analysis, security visibility, and PCI compliance. The company was backed by Battery Ventures, Glilot Capital Partners, Amplify Partners, and angel investor Shlomo Kramer. Palo Alto Networks announced the completed acquisition of LightCyber for $105 million in cash on February 28, 2017, and engineered its automated behavioral analytics into the Palo Alto Networks security platform. The independent LightCyber brand,
  product line, and web presence no longer exist; the lightcyber.com domain has since lapsed from Palo Alto Networks' control and now resolves to an unrelated third-party site. This profile is retained in the API Evangelist network as an acquired-company lead and carries no live API artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lightcyber.png
layout: provider
modified: '2026-07-19'
name: LightCyber
nav: Providers
network: true
overview: LightCyber is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Behavioral Analytics, and Network Traffic Analysis.
random_paper: 29
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.23
  coverage:
    artifact_dirs: 3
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lightcyber/lightcyber-2026-07-25T225112.png
security:
- kind: domain-security
  name: LightCyber Domain Security
  slug: lightcyber-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lightcyber
tags:
- Company
- Security
- Cybersecurity
- Behavioral Analytics
- Network Traffic Analysis
- UEBA
- Threat Detection
- Acquired
website: https://www.archive.org/
---
