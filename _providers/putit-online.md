---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for uploading files and generating short links. Documentation is at the API reference page, but no machine‑readable contract is published.
  name: Put It Online API
  slug: put-it-online-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/putit-online/plans/putit-online-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/putit-online-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/putit-online/llms/putit-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/putit-online-llms.txt
- group: auth
  href: https://artifacts.apis.io/putit-online/well-known/putit-online-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/putit-online-security.txt
- group: agent
  href: https://artifacts.apis.io/putit-online/well-known/putit-online-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/putit-online-well-known.yml
- group: other
  href: https://artifacts.apis.io/putit-online/hosts/putit-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/putit-online-hosts.yml
- group: other
  href: https://artifacts.apis.io/putit-online/vendors/putit-online-vendors.yml
  title: ''
  type: Vendors
  url: vendors/putit-online-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://putit.online/support
- group: auth
  title: ''
  type: Security
  url: https://putit.online/security
- group: commercial
  title: ''
  type: Pricing
  url: https://putit.online/pricing
- group: start
  title: ''
  type: Login
  url: https://putit.online/login
- group: auth
  href: https://artifacts.apis.io/putit-online/security/putit-online-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/putit-online-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/putit-online/security/putit-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/putit-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://putit.online/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://putit.online/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://putit.online/privacy
coverage:
  checked: '2026-11-22'
  detail: The provider lists an API reference page but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published.
  evidence:
  - status: 404
    url: https://putit.online/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Put It Online is a Singapore‑based file‑sharing service that lets users upload any type of file and instantly generate a short link for sharing. The platform offers free uploads for up to seven days and provides subscription plans for longer retention and higher volume. It includes AI‑powered features, a simple web interface, and an API for developers to integrate file upload and link generation into their applications.
image: https://putit.online/static/og/brand.png
layout: provider
modified: '2026-11-22'
name: Put It Online
nav: Providers
network: true
overview: 'Put It Online is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include File Sharing, URL Shorteners, Cloud Storage, and Singapore.


  Put It Online''s developer surface includes support, pricing, and 13 more developer resources.'
plans:
- name: Put It Online Plans Pricing
  plan_count: 1
  slug: putit-online-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 15.1
      score: 29.6
      weight: 0.15
    base: 19.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.6
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Put It Online Domain Security
  slug: putit-online-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Put It Online Vulnerability Disclosure
  slug: putit-online-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: putit-online
tags:
- File Sharing
- URL Shorteners
- Cloud Storage
- Singapore
website: https://putit.online/
---
