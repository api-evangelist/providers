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
- description: API for verifying professional licenses in Kansas, as documented on the provider's site.
  name: Kansas Professional License Verification API
  slug: kansas-professional-license-verification-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/ks-gov/hosts/ks-gov-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ks-gov-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://prolicenseverify.ks.gov/media/cms/KLVP_Guide_59a68a7ad8944.pdf
- group: auth
  href: https://artifacts.apis.io/ks-gov/security/ks-gov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ks-gov-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prolicenseverify.ks.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://prolicenseverify.ks.gov/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prolicenseverify.ks.gov/terms-of-use
coverage:
  checked: '2026-11-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing known API hosts.
  evidence:
  - status: 0
    url: https://api.ks.gov/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: The Kansas License Verification Portal, operated by the Kansas Department of Administration, provides a centralized platform for verifying professional licenses across state agencies. Established in 2024 following Senate Bill 66, the portal offers daily-updated license data, searchable by name, business, license number, and more. It serves individuals and organizations seeking to confirm licensing status, while noting that it is not the primary source of official records.
layout: provider
modified: '2026-11-09'
name: Kansas License Verification Portal
nav: Providers
network: true
overview: 'Kansas License Verification Portal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Government, Licensing, Kansas, Public Service, and Verification.


  Kansas License Verification Portal''s developer surface includes documentation and 5 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 13.3
      score: 5.9
      weight: 0.15
    base: 9.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.99
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ks-gov/ks-gov-2026-12-08T223514.png
security:
- kind: domain-security
  name: Kansas License Verification Portal Domain Security
  slug: ks-gov-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ks-gov
tags:
- Government
- Licensing
- Kansas
- Public Service
- Verification
website: https://prolicenseverify.ks.gov/
---
