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
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://scanlabsai.com/trust
- group: auth
  title: ''
  type: Security
  url: https://scanlabsai.com/intelligence
- group: agent
  href: https://artifacts.apis.io/scanlabsai-com/llms/scanlabsai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scanlabsai-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/scanlabsai-com/well-known/scanlabsai-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scanlabsai-com-security.txt
- group: agent
  href: https://artifacts.apis.io/scanlabsai-com/well-known/scanlabsai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scanlabsai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scanlabsai-com/hosts/scanlabsai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scanlabsai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scanlabsai-com/vendors/scanlabsai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scanlabsai-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/scanlabsai-com/security/scanlabsai-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/scanlabsai-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/scanlabsai-com/security/scanlabsai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scanlabsai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scanlabsai-com/security/scanlabsai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scanlabsai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scanlabsai.com/
- group: docs
  title: ''
  type: APIReference
  url: https://scanlabsai.com/mcp/
- group: commercial
  title: ''
  type: Pricing
  url: https://scanlabsai.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://scanlabsai.com/agency/login/
created: '2026-11-23'
description: ScanLabsAI provides an AI‑powered website security scanner and voice assistant that analyzes public web sites for vulnerabilities, OWASP Top 10 issues, CVEs, security headers, and compliance with standards such as PCI‑DSS, GDPR and ISO 27001. Users can run free scans, purchase credit packs for deeper analysis, and obtain a security badge. The platform also offers an intelligence hub, agency tools, and integration with Claude via an MCP server.
image: https://scanlabsai.com/og-image.png
layout: provider
modified: '2026-11-23'
name: ScanLabsAI
nav: Providers
network: true
overview: 'ScanLabsAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Artificial Intelligence, Vulnerability Scanning, Web Security, and Voice Assistant.


  ScanLabsAI''s developer surface includes API reference, pricing, support, and 11 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 10.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.97
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ScanLabsAI Domain Security
  slug: scanlabsai-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: ScanLabsAI Vulnerability Disclosure
  slug: scanlabsai-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: ScanLabsAI Trust Center
  slug: scanlabsai-com-trust-center
  summary_line: ISO 27001, PCI DSS, GDPR
slug: scanlabsai-com
tags:
- Security
- Artificial Intelligence
- Vulnerability Scanning
- Web Security
- Voice Assistant
website: https://scanlabsai.com/
---
