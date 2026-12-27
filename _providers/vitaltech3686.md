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
- description: API for the CoachCare remote care management platform, referenced from the provider's website and documentation links.
  name: CoachCare API
  slug: coachcare-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/vitaltech3686/hosts/vitaltech3686-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vitaltech3686-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coachcare.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coachcare.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.coachcare.com/insights/blog/
- group: auth
  href: https://artifacts.apis.io/vitaltech3686/security/vitaltech3686-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vitaltech3686-domain-security.yml
coverage:
  checked: '2026-12-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 400
    url: https://api.coachcare.com/openapi.json
  - status: 301
    url: https://api.vitaltech.com/openapi.json
  - status: 404
    url: https://vitaltech.com/openapi.json
  - status: 404
    url: https://www.coachcare.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Vitaltech3686 is a stub entry in the API Evangelist catalog representing a company identified from secondary-market sources. The provider’s public presence and detailed information are currently unavailable, and no verifiable website or documentation has been located. This entry awaits further discovery and verification of the company’s official domain, services, and API offerings.
image: https://www.coachcare.com/wp-content/uploads/2026/11/00-CoachCare-Social-Sharing-1200x630-1.png
layout: provider
modified: '2026-12-24'
name: Vitaltech3686
nav: Providers
network: true
overview: 'Vitaltech3686 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Remote Care, and Platform.


  Vitaltech3686''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.04
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vitaltech3686 Domain Security
  slug: vitaltech3686-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vitaltech3686
tags:
- Company
- Healthcare
- Remote Care
- Platform
---
