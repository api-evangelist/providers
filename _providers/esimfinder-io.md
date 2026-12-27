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
- description: API for eSIM Finder services, referenced in the developer portal at https://mcp.esimfinder.io/api (redirects to https://esimfinder.io/api).
  name: eSIM Finder API
  slug: esim-finder-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/esimfinder-io/llms/esimfinder-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/esimfinder-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/esimfinder-io/well-known/esimfinder-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/esimfinder-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/esimfinder-io/hosts/esimfinder-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/esimfinder-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/esimfinder-io/vendors/esimfinder-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/esimfinder-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/esimfinder-io/security/esimfinder-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/esimfinder-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://esimfinder.io/
- group: docs
  title: ''
  type: Documentation
  url: https://esimfinder.io/esim
- group: company
  title: ''
  type: Blog
  url: https://esimfinder.io/blog
- group: operate
  title: ''
  type: FAQ
  url: https://esimfinder.io/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://esimfinder.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://esimfinder.io/terms
coverage:
  checked: '2026-11-07'
  detail: All attempts to fetch OpenAPI specs from api.esimfinder.io returned HTTP 403, and no documentation host provides a machine‑readable contract.
  evidence:
  - status: 403
    url: https://api.esimfinder.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: eSIM Finder provides a travel eSIM service allowing users to purchase and install data‑only eSIMs for over 190 countries. The platform offers an Annual Travel Pass with flexible monthly data bundles, a user‑friendly mobile app for iOS and Android, and integrates with Breeze from eSIM Go for secure checkout. It aims to simplify global mobile connectivity for travelers without the need for physical SIM cards.
image: https://esimfinder.io/storage/app/uploads/public/6a1/975/fdb/6a1975fdb615c568365547.jpg
layout: provider
modified: '2026-11-07'
name: eSIM Finder
nav: Providers
network: true
overview: 'eSIM Finder is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, eSIM, Mobile, Data, and Connectivity.


  eSIM Finder''s developer surface includes documentation, engineering blog, FAQ, and 8 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 12.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.17
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: eSIM Finder Domain Security
  slug: esimfinder-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: esimfinder-io
tags:
- Travel
- eSIM
- Mobile
- Data
- Connectivity
- Company
website: https://esimfinder.io/
---
