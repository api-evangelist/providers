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
- group: other
  href: https://artifacts.apis.io/maltiverse/hosts/maltiverse-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maltiverse-hosts.yml
- group: other
  href: https://artifacts.apis.io/maltiverse/vendors/maltiverse-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maltiverse-vendors.yml
- group: build
  href: https://artifacts.apis.io/maltiverse/packages/maltiverse-packages.yml
  title: ''
  type: SDKs
  url: packages/maltiverse-packages.yml
- group: build
  href: https://artifacts.apis.io/maltiverse/packages/maltiverse-packages.yml
  title: ''
  type: Packages
  url: packages/maltiverse-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.maltiverse.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/maltiverse
- group: auth
  href: https://artifacts.apis.io/maltiverse/security/maltiverse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maltiverse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maltiverse.com/
coverage:
  checked: '2026-11-16'
  detail: No public API documentation or machine-readable contract was found on maltiverse.com or its subdomains.
  evidence:
  - status: 404
    url: https://api.maltiverse.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-16'
description: Maltiverse provides actionable threat intelligence through its public API, delivering data on malicious domains, IPs, hashes, and other indicators of compromise. The service enables security teams, researchers, and developers to integrate real‑time cyber threat feeds into their workflows, supporting automated detection, enrichment, and response. By exposing a RESTful interface, Maltiverse allows programmatic access to curated intelligence, helping organizations improve their security posture and reduce exposure to emerging threats.
layout: provider
modified: '2026-11-16'
name: Maltiverse
nav: Providers
network: true
overview: 'Maltiverse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Threat Intelligence, Cybersecurity, Threat Feed, and Malware.


  Maltiverse''s developer surface includes documentation and 7 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.55
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 4.8
  previous_composite: 4.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maltiverse/maltiverse-2026-12-08T225854.png
security:
- kind: domain-security
  name: Maltiverse Domain Security
  slug: maltiverse-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: maltiverse
tags:
- Company
- Threat Intelligence
- Cybersecurity
- Threat Feed
- Malware
website: https://maltiverse.com/
---
