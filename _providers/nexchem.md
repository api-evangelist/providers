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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides chemical material data and analytics platforms for industrial clients.
  name: Nexchem API
  slug: nexchem-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/nexchem/well-known/nexchem-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nexchem-well-known.yml
- group: other
  href: https://artifacts.apis.io/nexchem/hosts/nexchem-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nexchem-hosts.yml
- group: other
  href: https://artifacts.apis.io/nexchem/vendors/nexchem-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nexchem-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nexchem/security/nexchem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexchem-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nexchem.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.nexchem.net/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nexchem.net/
- group: docs
  title: ''
  type: APIReference
  url: https://api.nexchem.net/
- group: operate
  title: ''
  type: Support
  url: https://support.nexchem.net/
coverage:
  checked: '2026-11-30'
  detail: Developer portal and docs return Cloudflare 525 errors, indicating access is restricted to authorized users.
  evidence:
  - status: 525
    url: https://developer.nexchem.net/
  - status: 525
    url: https://docs.nexchem.net/
  reason: auth-required
  state: gated
created: '2026-11-30'
description: Nexchem provides chemical material data and analytics platforms for industrial clients, offering APIs that deliver real‑time inventory, safety data sheets, and compliance information. The company focuses on integrating global material support services, enabling manufacturers to streamline procurement, regulatory reporting, and product lifecycle management through programmable interfaces.
layout: provider
modified: '2026-11-30'
name: Nexchem
nav: Providers
network: true
overview: 'Nexchem is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Nexchem''s developer surface includes documentation, API reference, support, and 6 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 7.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.22
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.1
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 6.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nexchem Domain Security
  slug: nexchem-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: nexchem
tags:
- Company
website: https://nexchem.net/
---
