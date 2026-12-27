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
  href: https://artifacts.apis.io/prs/well-known/prs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prs-well-known.yml
- group: other
  href: https://artifacts.apis.io/prs/hosts/prs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prs-hosts.yml
- group: other
  href: https://artifacts.apis.io/prs/vendors/prs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prsformusic.com/legal-policy-hub/terms-conditions-prize-draw
- group: operate
  title: ''
  type: Support
  url: https://help.prsformusic.com/s/
- group: start
  title: ''
  type: SignUp
  url: https://www.prsformusic.com/music-and-royalties/register-and-manage-music
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prsformusic.com/legal-policy-hub/privacy-notice
- group: company
  title: ''
  type: Newsroom
  url: https://www.prsformusic.com/news-and-insights/press
- group: docs
  title: ''
  type: Documentation
  url: https://help.prsformusic.com/
- group: auth
  href: https://artifacts.apis.io/prs/security/prs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prsformusic.com/
- group: commercial
  href: https://artifacts.apis.io/prs/terms/prs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prs/privacy/prs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prs/eligibility/prs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prs-eligibility.yml
coverage:
  checked: 2026-09-23
  detail: Documentation is served as a JavaScript-rendered help portal with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://help.prsformusic.com/s/
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-23'
description: PRS for Music is the UK’s leading performing rights organisation representing songwriters, composers and music publishers. It collects royalties on behalf of its members when music is used across broadcast, streaming, live performance and public venues, ensuring creators are fairly compensated. The organisation also provides licensing solutions for businesses and supports a wide range of music-related services and initiatives.
layout: provider
modified: '2026-09-23'
name: PRS for Music
nav: Providers
network: true
overview: 'PRS for Music is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Royalties, Licensing, and Rights.


  PRS for Music''s developer surface includes support, signup flow, documentation, and 11 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 15.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.45
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 15.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prs/prs-2026-10-11T112916.png
security:
- kind: domain-security
  name: PRS for Music Domain Security
  slug: prs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prs
tags:
- Company
- Music
- Royalties
- Licensing
- Rights
website: https://prsformusic.com/
---
