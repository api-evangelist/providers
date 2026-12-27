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
- description: Mygate provides a comprehensive society management ERP platform. Public documentation is limited to marketing pages without machine‑readable API specifications.
  name: Mygate API
  slug: mygate-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/mygate8248/hosts/mygate8248-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mygate8248-hosts.yml
- group: other
  href: https://artifacts.apis.io/mygate8248/vendors/mygate8248-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mygate8248-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mygate.com/terms-and-conditions/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mygate.com/
- group: auth
  title: ''
  type: Security
  url: https://mygate.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mygate.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://mygate.com/blog/
- group: auth
  href: https://artifacts.apis.io/mygate8248/security/mygate8248-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mygate8248-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mygate8248/security/mygate8248-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mygate8248-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mygate.com
coverage:
  checked: '2026-12-16'
  detail: Public pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications were found despite probing all known hosts.
  evidence:
  - status: 200
    url: https://mygate.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Mygate provides a comprehensive society management ERP for housing societies, resident welfare associations (RWAs), and gated communities in India. The platform integrates accounting, billing, visitor management, helpdesk, facility management, vendor payments, compliance, and communication into a single cloud solution. It supports multi‑community scaling, GST‑ready invoicing, bank reconciliation, and real‑time financial reporting, helping societies streamline operations and improve resident experience.
layout: provider
modified: '2026-12-16'
name: Mygate
nav: Providers
network: true
overview: 'Mygate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Society Management, ERP, Resident App, Smart Locks, and Ad Platform.


  Mygate''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 15.1
      score: 22.7
      weight: 0.15
    base: 12.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.45
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 53.6
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mygate Domain Security
  slug: mygate8248-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mygate Vulnerability Disclosure
  slug: mygate8248-vulnerability-disclosure
  summary_line: no policy recorded
slug: mygate8248
tags:
- Society Management
- ERP
- Resident App
- Smart Locks
- Ad Platform
- RWAs
- Housing Communities
website: https://mygate.com
---
