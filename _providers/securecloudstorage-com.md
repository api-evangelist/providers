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
- group: agent
  href: https://artifacts.apis.io/securecloudstorage-com/llms/securecloudstorage-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/securecloudstorage-com-llms.txt
- group: other
  href: https://artifacts.apis.io/securecloudstorage-com/hosts/securecloudstorage-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/securecloudstorage-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://securecloudstorage.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://securecloudstorage.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/securecloudstorage-com/security/securecloudstorage-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/securecloudstorage-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://securecloudstorage.com/
coverage:
  checked: '2026-11-24'
  detail: Secure Cloud Storage provides review content and does not expose a public API.
  evidence:
  - status: 200
    url: https://securecloudstorage.com/
  reason: not-a-software-company
  state: none
created: '2026-11-23'
description: Secure Cloud Storage provides independent reviews and comparisons of end-to-end encrypted, zero‑knowledge cloud storage providers. It offers detailed security, price, and feature analyses, along with setup and migration guides to help users choose the right encrypted storage solution for their needs. The site includes a searchable database, methodology transparency, and expert insights from the founder Curtis White.
image: https://sfo3.digitaloceanspaces.com/scs-prod/static/img/og-default.4ca6dbe797b3.png
layout: provider
modified: '2026-11-23'
name: Secure Cloud Storage
nav: Providers
network: true
overview: Secure Cloud Storage is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud Storage, Encryption, Security, Privacy, and Reviews.
random_paper: 23
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.95
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Secure Cloud Storage Domain Security
  slug: securecloudstorage-com-domain-security
  summary_line: TLSv1.3
slug: securecloudstorage-com
tags:
- Cloud Storage
- Encryption
- Security
- Privacy
- Reviews
website: https://securecloudstorage.com/
---
