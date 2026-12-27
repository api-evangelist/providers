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
  href: https://artifacts.apis.io/getsortio-com/well-known/getsortio-com-getsortio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getsortio-com-getsortio-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.getsortio.com/security
- group: agent
  href: https://artifacts.apis.io/getsortio-com/llms/getsortio-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getsortio-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/getsortio-com/well-known/getsortio-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getsortio-com-www-security.txt
- group: auth
  href: https://artifacts.apis.io/getsortio-com/well-known/getsortio-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getsortio-com-security.txt
- group: agent
  href: https://artifacts.apis.io/getsortio-com/well-known/getsortio-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getsortio-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getsortio-com/hosts/getsortio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getsortio-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getsortio-com/vendors/getsortio-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getsortio-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getsortio-com/security/getsortio-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getsortio-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getsortio-com/security/getsortio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getsortio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getsortio.com/
coverage:
  checked: '2026-11-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on any probed host.
  evidence:
  - status: 0
    url: https://api.getsortio.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Sortio provides an AI‑powered file sorting application for macOS and Windows. Users describe how they want files organized in plain English, preview moves, and undo actions. The service offers a free trial and targets both individual and business users seeking automated file management.
image: https://www.getsortio.com/hero.png
layout: provider
modified: '2026-11-10'
name: Sortio
nav: Providers
network: true
overview: Sortio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, File Management, macOS, Windows, and Automation.
random_paper: 36
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.29
  coverage:
    artifact_dirs: 9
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 5.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getsortio-com/getsortio-com-2026-12-08T212217.png
security:
- kind: domain-security
  name: Sortio Domain Security
  slug: getsortio-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sortio Vulnerability Disclosure
  slug: getsortio-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: getsortio-com
tags:
- Artificial Intelligence
- File Management
- macOS
- Windows
- Automation
website: https://getsortio.com/
---
