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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for querying Bitcoin intelligence data and accessing MCP tools.
  name: BTCDecoded API
  slug: btcdecoded-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://btcdecoded.org/security/
- group: agent
  href: https://artifacts.apis.io/btcdecoded-org/llms/btcdecoded-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/btcdecoded-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/btcdecoded-org/well-known/btcdecoded-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/btcdecoded-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/btcdecoded-org/hosts/btcdecoded-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/btcdecoded-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/btcdecoded-org/vendors/btcdecoded-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/btcdecoded-org-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://btcdecoded.org/security/
- group: auth
  href: https://artifacts.apis.io/btcdecoded-org/security/btcdecoded-org-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/btcdecoded-org-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/btcdecoded-org/security/btcdecoded-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/btcdecoded-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://btcdecoded.org/
- group: docs
  title: ''
  type: Documentation
  url: https://btcdecoded.org/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://btcdecoded.org/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://btcdecoded.org/for-agents/
- group: operate
  title: ''
  type: Support
  url: https://btcdecoded.org/support/
- group: company
  title: ''
  type: Blog
  url: https://btccommons.substack.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BTCDecoded
- group: commercial
  title: ''
  type: Pricing
  url: https://btcdecoded.org/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://btcdecoded.org/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://btcdecoded.org/privacy/
- group: commercial
  href: https://artifacts.apis.io/btcdecoded-org/terms/btcdecoded-org-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/btcdecoded-org-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/btcdecoded-org/privacy/btcdecoded-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/btcdecoded-org-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/btcdecoded-org/ai-preferences/btcdecoded-org-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/btcdecoded-org-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/btcdecoded-org/data-license/btcdecoded-org-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/btcdecoded-org-data-license.yml
coverage:
  checked: '2026-11-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on the provider’s API host.
  evidence:
  - status: 0
    url: https://api.btcdecoded.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: BTCDecoded provides an open, searchable intelligence platform for Bitcoin public coordination records. It aggregates data from IRC, mailing lists, GitHub, project repositories, core announcements, podcasts, and academic papers. Users can query the index, access documentation, and explore plans, with optional Lightning payment for premium access. The service emphasizes decentralization, no KYC, and offers tools via a Model Context Protocol (MCP) for developers.
image: https://btcdecoded.org/assets/og.jpg
layout: provider
modified: '2026-11-03'
name: BTCDecoded
nav: Providers
network: true
overview: 'BTCDecoded is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Bitcoin, Intelligence, Open Source, and Decentralization.


  BTCDecoded''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 16 more developer resources.'
random_paper: 38
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 25.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.03
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BTCDecoded Domain Security
  slug: btcdecoded-org-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: BTCDecoded Trust Center
  slug: btcdecoded-org-trust-center
  summary_line: trust center published
slug: btcdecoded-org
tags:
- Bitcoin
- Intelligence
- Open Source
- Decentralization
website: https://btcdecoded.org/
---
