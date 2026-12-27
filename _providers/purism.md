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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Purism's Librem 5 developer documentation describes the on-device APIs applications use on the phone -- D-Bus interfaces such as the on-screen keyboard service sm.puri.OSK0, the feedbackd haptic/audio
  name: Librem 5 Device APIs
  slug: librem-5-apis
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/purism/well-known/purism-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/purism-well-known.yml
- group: other
  href: https://artifacts.apis.io/purism/hosts/purism-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/purism-hosts.yml
- group: other
  href: https://artifacts.apis.io/purism/vendors/purism-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/purism-vendors.yml
- group: build
  href: https://artifacts.apis.io/purism/packages/purism-packages.yml
  title: ''
  type: SDKs
  url: packages/purism-packages.yml
- group: build
  href: https://artifacts.apis.io/purism/packages/purism-packages.yml
  title: ''
  type: Packages
  url: packages/purism-packages.yml
- group: auth
  href: https://artifacts.apis.io/purism/security/purism-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/purism-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://puri.sm
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.puri.sm/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.puri.sm/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.puri.sm/Hardware/Archive/L13/get_started.html
- group: operate
  title: ''
  type: Support
  url: https://docs.puri.sm/about/contact.html
- group: operate
  title: ''
  type: Forum
  url: https://forums.puri.sm/
- group: company
  title: ''
  type: Blog
  url: https://puri.sm/posts/
- group: company
  title: ''
  type: Newsroom
  url: https://puri.sm/news
- group: other
  title: ''
  type: Leadership
  url: https://puri.sm/about/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/purism
- group: build
  title: ''
  type: SourceCode
  url: https://source.puri.sm/
- group: other
  title: ''
  type: Policies
  url: https://puri.sm/policies/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.puri.sm/Services/l1/privacy.html
- group: auth
  title: ''
  type: Security
  url: https://puri.sm/security/
- group: other
  title: ''
  type: Shop
  url: https://shop.puri.sm/
- group: company
  title: ''
  type: Mastodon
  url: https://social.librem.one/@purism
coverage:
  checked: '2026-12-24'
  detail: Purism's developer portal documents only on-device Librem 5 D-Bus and library APIs (sm.puri.OSK0, feedbackd, Phosh) in prose pages, with no OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract published and no hosted web API host (api.puri.sm does not resolve).
  evidence:
  - status: 200
    url: https://developer.puri.sm/Librem5/APIs.html
  - status: 200
    url: https://developer.puri.sm/Librem5/APIs/Application.html
  - status: 200
    url: https://developer.puri.sm/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Purism designs and sells privacy- and security-focused hardware -- the Librem 5 phone, Librem laptops, mini PCs, servers, the Librem Key and post-quantum communications devices -- running its own free-software operating system, PureOS. Its developer portal and user documentation cover PureOS, Librem hardware and Librem One services, with source code hosted on its own GitLab (source.puri.sm).
image: https://puri.sm/wp-content/uploads/2024/01/startengine-l5-disconnect.jpg
layout: provider
modified: '2026-12-24'
name: Purism
nav: Providers
network: true
overview: 'Purism is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Privacy, Security, and Open Source.


  Purism''s developer surface includes documentation, getting-started guide, support, engineering blog, and 18 more developer resources.'
plans:
- name: Purism Plans Pricing
  plan_count: 0
  slug: purism-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Purism Rate Limits
  slug: purism-rate-limits
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 18.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.75
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 60.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Purism Domain Security
  slug: purism-domain-security
  summary_line: TLSv1.2 · DMARC
slug: purism
tags:
- Company
- Hardware
- Privacy
- Security
- Open Source
- Linux
- Smartphones
- Laptops
website: https://puri.sm
---
