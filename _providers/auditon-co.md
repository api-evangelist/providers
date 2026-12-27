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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://auditon.co/trust.html#disclosure
- group: agent
  href: https://artifacts.apis.io/auditon-co/llms/auditon-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/auditon-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/auditon-co/well-known/auditon-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/auditon-co-security.txt
- group: agent
  href: https://artifacts.apis.io/auditon-co/well-known/auditon-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/auditon-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/auditon-co/hosts/auditon-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/auditon-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/auditon-co/vendors/auditon-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/auditon-co-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://auditon.co/privacy.html
- group: auth
  href: https://artifacts.apis.io/auditon-co/security/auditon-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/auditon-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/auditon-co/security/auditon-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auditon-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://auditon.co/
- group: other
  href: https://artifacts.apis.io/auditon-co/privacy/auditon-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/auditon-co-privacy-policy.yml
coverage:
  checked: '2026-11-02'
  detail: Access to the MCP endpoint https://auditon.co/mcp is blocked by Cloudflare challenge, preventing contract discovery.
  evidence:
  - status: 403
    url: https://auditon.co/mcp
  reason: auth-required
  state: gated
created: '2026-11-02'
description: Auditon provides managed, continuous vulnerability scanning services tailored for small security teams. Based in Sofia, Bulgaria, it offers scheduled scans, audit‑ready evidence, and detailed reporting to satisfy ISO 27001 and SOC 2 compliance requirements. The platform integrates open‑source tools like ZAP, Nuclei, Nmap, and testssl, delivering findings, remediation tracking, and SLA metrics through a unified dashboard.
layout: provider
modified: '2026-11-02'
name: Auditon
nav: Providers
network: true
overview: Auditon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Vulnerability Scanning, Software-as-a-Service, Compliance, and Small-Team.
random_paper: 11
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 10.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.5
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - bulgaria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/auditon-co/auditon-co-2026-12-08T193252.png
security:
- kind: domain-security
  name: Auditon Domain Security
  slug: auditon-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Auditon Vulnerability Disclosure
  slug: auditon-co-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: auditon-co
tags:
- Security
- Vulnerability Scanning
- Software-as-a-Service
- Compliance
- Small-Team
website: https://auditon.co/
---
