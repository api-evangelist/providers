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
  href: https://artifacts.apis.io/ostra-security/security/ostra-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ostra-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ostrasecurity.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ostrasecurity.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ostrasecurity.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.ostrasecurity.com/contact
- group: build
  title: ''
  type: Integrations
  url: https://www.ostrasecurity.com/integrations
created: '2026-07-17'
description: Ostra Security is a managed security services provider (MSSP) that delivers enterprise-grade cybersecurity as an outcome-focused, fully managed service under the tagline "Your Trusted Cybersecurity Team." Its Pulse platform consolidates managed detection and response (MDR), managed SIEM, endpoint security, penetration testing, and risk and cyber maturity assessments, and integrates with 90-plus third-party security and enterprise tools including CrowdStrike, SentinelOne, Microsoft Sentinel/Defender, Palo Alto Networks, Tenable, Okta, and the major cloud platforms. Ostra serves finance, education, healthcare, legal, manufacturing, retail, and trades customers, emphasizing measurable risk reduction, board-ready reporting, and partnership over raw alerting. It is backed by General Catalyst. As of this profile the company publishes no public developer API, developer portal, SDK, or API reference; this entry captures its identity and public web surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ostra-security.png
layout: provider
modified: '2026-07-20'
name: Ostra Security
nav: Providers
network: true
overview: 'Ostra Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Managed Security, and MSSP.


  Ostra Security''s developer surface includes engineering blog, pricing, support, and 3 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.87
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.9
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
screenshot: https://apis.io/screenshots/ostra-security/ostra-security-2026-08-07T191019.png
security:
- kind: domain-security
  name: Ostra Security Domain Security
  slug: ostra-security-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ostra-security
tags:
- Company
- Security
- Cybersecurity
- Managed Security
- MSSP
- Managed Detection and Response
- SIEM
- Endpoint Security
website: https://www.ostrasecurity.com/
---
