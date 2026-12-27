---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SongSelect provides worship music catalog and licensing tools.
  name: SongSelect API
  slug: songselect-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/ccli/plans/ccli-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ccli-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/ccli/security/ccli-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ccli-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ccli/conformance/ccli-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ccli-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ccli/well-known/ccli-songselect-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ccli-songselect-security.txt
- group: auth
  href: https://artifacts.apis.io/ccli/well-known/ccli-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ccli-security.txt
- group: agent
  href: https://artifacts.apis.io/ccli/well-known/ccli-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ccli-well-known.yml
- group: other
  href: https://artifacts.apis.io/ccli/hosts/ccli-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ccli-hosts.yml
- group: other
  href: https://artifacts.apis.io/ccli/vendors/ccli-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ccli-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://ccli.com/support
- group: other
  title: ''
  type: Leadership
  url: https://ccli.com/au/en/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://ccli.com/kr/en/onboarding-your-church
- group: auth
  href: https://artifacts.apis.io/ccli/security/ccli-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ccli-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ccli/security/ccli-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ccli-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ccli.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ccli.com/us/en/
- group: docs
  title: ''
  type: Documentation
  url: https://ccli.com/us/en/
- group: docs
  title: ''
  type: APIReference
  url: https://songselect.ccli.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ccli.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ccli.com/privacy-policy/
coverage:
  checked: '2026-11-16'
  detail: The provider's documentation pages are HTML without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://songselect.ccli.com/
  - status: 200
    url: https://ccli.com/us/en/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: CCLI SongSelect provides licensing solutions and digital tools for churches, worship teams, and songwriters. It offers a comprehensive catalog of songs, lyric videos, and copyright licensing services, enabling churches to legally use music in worship, rehearsals, and streaming. The platform includes features such as automated reporting, family licensing, and access to a large library of worship music, supporting both small congregations and large ministries.
image: https://ccli-com-cdn.ccli.com/assets/social_share_733d54716f.png
layout: provider
modified: '2026-11-15'
name: CCLI SongSelect
nav: Providers
network: true
overview: 'CCLI SongSelect is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Licensing, Worship, and Technology.


  CCLI SongSelect''s developer surface includes support, getting-started guide, documentation, API reference, and 15 more developer resources.'
plans:
- name: CCLI SongSelect Plans Pricing
  plan_count: 2
  slug: ccli-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    base: 19.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.42
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 69.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CCLI SongSelect Domain Security
  slug: ccli-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CCLI SongSelect Vulnerability Disclosure
  slug: ccli-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ccli
tags:
- Company
- Music
- Licensing
- Worship
- Technology
website: https://ccli.com/
---
