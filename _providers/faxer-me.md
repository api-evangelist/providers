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
api_count: 1
apis:
- description: Faxer provides an API documented at its MCP page.
  name: Faxer API
  slug: faxer-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/faxer-me/security/faxer-me-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/faxer-me-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/faxer-me/llms/faxer-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/faxer-me-llms.txt
- group: auth
  href: https://artifacts.apis.io/faxer-me/well-known/faxer-me-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/faxer-me-security.txt
- group: agent
  href: https://artifacts.apis.io/faxer-me/well-known/faxer-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/faxer-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/faxer-me/hosts/faxer-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/faxer-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/faxer-me/vendors/faxer-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/faxer-me-vendors.yml
- group: auth
  href: https://artifacts.apis.io/faxer-me/security/faxer-me-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/faxer-me-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/faxer-me/security/faxer-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/faxer-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://faxer.me/
coverage:
  checked: '2026-11-07'
  detail: MCP documentation page provides only HTML without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://faxer.me/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Faxer provides an online fax service allowing users to send faxes instantly via a web browser or mobile app without a fax machine, subscription, or account. Pricing is pay‑per‑fax starting at $1 for the first page and $0.25 for each additional page. The service includes PDF uploads, cover pages, secure transmission, and real‑time delivery status, with iOS and Android apps available.
image: https://faxer.me/og-image.png
layout: provider
modified: '2026-11-07'
name: Faxer
nav: Providers
network: true
overview: Faxer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fax, Online Fax, Software-as-a-Service, Payments, and Communications.
random_paper: 29
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 19.5
      score: 14.0
      weight: 0.15
    base: 8.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.91
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Faxer Domain Security
  slug: faxer-me-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Faxer Vulnerability Disclosure
  slug: faxer-me-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: faxer-me
tags:
- Fax
- Online Fax
- Software-as-a-Service
- Payments
- Communications
website: https://faxer.me/
---
