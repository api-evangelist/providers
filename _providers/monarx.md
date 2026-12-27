---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for managing Monarx command center, fleet management and threat protection.
  name: Monarx Command Center API
  slug: monarx-command-center-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/monarx/authentication/monarx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/monarx-authentication.yml
- group: agent
  href: https://artifacts.apis.io/monarx/llms/monarx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monarx-llms.txt
- group: auth
  href: https://artifacts.apis.io/monarx/well-known/monarx-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/monarx-support-security.txt
- group: auth
  href: https://artifacts.apis.io/monarx/well-known/monarx-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/monarx-app-security.txt
- group: agent
  href: https://artifacts.apis.io/monarx/well-known/monarx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/monarx-well-known.yml
- group: other
  href: https://artifacts.apis.io/monarx/hosts/monarx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/monarx-hosts.yml
- group: other
  href: https://artifacts.apis.io/monarx/vendors/monarx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/monarx-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.monarx.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.monarx.com/get-started
- group: auth
  href: https://artifacts.apis.io/monarx/security/monarx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monarx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.monarx.com/
coverage:
  checked: '2026-12-16'
  detail: Documentation pages are HTML rendered without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.monarx.com/platform/command-center-apis
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: Monarx provides AI‑powered website and server security solutions for web hosting providers. Their platform offers threat detection, automated removal, real‑time shielding, global honeynet intelligence, and a command‑center API for fleet management. Founded by security veterans, Monarx aims to protect the world’s websites and enable partners to reduce support costs while improving protection against modern malware and attacks.
image: https://23829038.fs1.hubspotusercontent-na1.net/hubfs/23829038/Open%20Graph/Monarx%20Home.png
layout: provider
modified: '2026-12-16'
name: Monarx
nav: Providers
network: true
overview: 'Monarx is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Web Hosting, Artificial Intelligence, and Threat Detection.


  Monarx''s developer surface includes authentication, support, getting-started guide, and 8 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.14
      facet: regulatory
      mean: 15.1
      score: 14.2
      weight: 0.15
    base: 14.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.18
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Monarx Authentication
  slug: monarx-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Monarx Domain Security
  slug: monarx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: monarx
tags:
- Company
- Security
- Web Hosting
- Artificial Intelligence
- Threat Detection
website: https://www.monarx.com/
---
