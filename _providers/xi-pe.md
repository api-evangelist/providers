---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Simple pastebin service with plain‑text API allowing POST of any text and receiving a short URL that expires after seven days. No account or API key required.
  name: xi.pe Pastebin API
  slug: xipe-pastebin-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/xi-pe/security/xi-pe-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/xi-pe-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/xi-pe/llms/xi-pe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xi-pe-llms.txt
- group: auth
  href: https://artifacts.apis.io/xi-pe/well-known/xi-pe-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xi-pe-security.txt
- group: agent
  href: https://artifacts.apis.io/xi-pe/well-known/xi-pe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xi-pe-well-known.yml
- group: other
  href: https://artifacts.apis.io/xi-pe/hosts/xi-pe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xi-pe-hosts.yml
- group: other
  href: https://artifacts.apis.io/xi-pe/vendors/xi-pe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xi-pe-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xi.pe/privacy
- group: auth
  href: https://artifacts.apis.io/xi-pe/security/xi-pe-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xi-pe-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xi-pe/security/xi-pe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xi-pe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xi.pe/
coverage:
  checked: '2026-11-29'
  detail: Provider documentation at https://xi.pe/ offers no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://xi.pe/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: xi.pe provides a simple pastebin service with a plain‑text API. Users can POST any text and receive a short URL that expires after seven days. The service requires no account, API key, or JSON envelope, making it easy to share logs, code snippets, or other text data across conversations and tools. It supports optional long URLs, custom TTLs, and returns expiration headers. The platform emphasizes privacy warnings and is intended for temporary, shareable text storage.
layout: provider
modified: '2026-11-28'
name: xi.pe
nav: Providers
network: true
overview: xi.pe is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Pastebin, CLI, and Syntax Highlighting.
random_paper: 3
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
    base: 10.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.53
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 71.4
    operational_transparency: 9.5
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
security:
- kind: domain-security
  name: xi.pe Domain Security
  slug: xi-pe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: xi.pe Vulnerability Disclosure
  slug: xi-pe-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: xi-pe
tags:
- Pastebin
- CLI
- Syntax Highlighting
website: https://xi.pe/
---
