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
- group: operate
  title: ''
  type: Support
  url: https://support.github.com?tags=dotcom-footer
- group: start
  title: ''
  type: SignUp
  url: https://github.com/signup?ref_cta=Sign+up&ref_loc=header+logged+out&ref_page=%2F%3Cuser-name%3E%2F%3Crepo-name%3E%2Fwiki%2Findex&source=header-repo&source_repo=microg%2FGmsCore
- group: commercial
  title: ''
  type: Pricing
  url: https://github.com/pricing
- group: other
  href: https://artifacts.apis.io/microg/hosts/microg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microg-hosts.yml
- group: other
  href: https://artifacts.apis.io/microg/vendors/microg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microg-vendors.yml
- group: build
  href: https://artifacts.apis.io/microg/packages/microg-packages.yml
  title: ''
  type: SDKs
  url: packages/microg-packages.yml
- group: build
  href: https://artifacts.apis.io/microg/packages/microg-packages.yml
  title: ''
  type: Packages
  url: packages/microg-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/microg/GmsCore/security
- group: auth
  href: https://artifacts.apis.io/microg/security/microg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://microg.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microg
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/microg/GmsCore/wiki
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/microg/GmsCore/releases
coverage:
  checked: '2026-11-24'
  detail: microg.org redirects to the GmsCore GitHub wiki; microG ships on-device Android libraries (Maven Central org.microg.gms) and reimplements Google's protocols, but runs no hosted API of its own (api.microg.org does not resolve).
  evidence:
  - status: 200
    url: https://microg.org/
  - status: 404
    url: https://microg.org/llms.txt
  - status: 0
    url: https://api.microg.org/
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: microG is a free and open-source project (Apache 2.0) that reimplements Google's proprietary Android user-space apps and libraries, chiefly GmsCore (microG Services), a re-implementation of Google Play Services, plus companion components such as the microG Companion (vending) app and UnifiedNlp. It is distributed as Android APKs and as Maven Central libraries (org.microg.gms:play-services-*). microG does not operate a public hosted web API; its .proto files reimplement Google's own wire protocols.
image: https://opengraph.githubassets.com/76a37131f23bc2441d7955a085e73acc9f693c2771a313526f392021b322745b/microg/GmsCore
layout: provider
modified: '2026-11-24'
name: microG
nav: Providers
network: true
overview: 'microG is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Open Source, Android, Mobile, and Google Play Services.


  microG''s developer surface includes support, signup flow, pricing, documentation, changelog, and 8 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 16.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.61
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: microG Domain Security
  slug: microg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: microg
tags:
- Company
- Open Source
- Android
- Mobile
- Google Play Services
- Privacy
website: https://microg.org/
---
