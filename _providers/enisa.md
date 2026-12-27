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
  url: https://csirtsnetwork.eu/homepage/cvd
- group: auth
  href: https://artifacts.apis.io/enisa/well-known/enisa-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/enisa-security.txt
- group: agent
  href: https://artifacts.apis.io/enisa/well-known/enisa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enisa-well-known.yml
- group: other
  href: https://artifacts.apis.io/enisa/hosts/enisa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enisa-hosts.yml
- group: auth
  href: https://artifacts.apis.io/enisa/security/enisa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/enisa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/enisa/security/enisa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enisa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://euvd.enisa.europa.eu/
created: '2026-11-16'
description: ENISA EUVD (European Union Vulnerability Database) is a public service operated by the European Union Agency for Cybersecurity (ENISA). It provides a centralized repository of vulnerability information, offering searchable data, analysis, and metrics to help organisations assess and mitigate security risks. The platform aims to improve cybersecurity awareness across EU member states by aggregating vulnerability reports, linking them to relevant standards, and supporting coordinated vulnerability disclosure processes. While the service is currently unavailable, its intended role is to serve as a comprehensive reference for security professionals and policymakers.
image: https://euvd.enisa.europa.eu/enisa-database-preview.png
layout: provider
modified: '2026-11-16'
name: ENISA EUVD
nav: Providers
network: true
overview: ENISA EUVD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Vulnerabilities, EU, Public Service, and ENISA.
random_paper: 8
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 6.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.95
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 6.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ENISA EUVD Domain Security
  slug: enisa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: ENISA EUVD Vulnerability Disclosure
  slug: enisa-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: enisa
tags:
- Security
- Vulnerabilities
- EU
- Public Service
- ENISA
website: https://euvd.enisa.europa.eu/
---
