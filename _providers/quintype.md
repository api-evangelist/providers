---
access_model:
  confidence: low
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
asyncapis:
- description: ''
  name: Quintype Webhooks
  slug: quintype-webhooks
common:
- group: design
  href: https://artifacts.apis.io/quintype/asyncapi/quintype-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/quintype-webhooks.yml
- group: build
  href: https://artifacts.apis.io/quintype/cli/quintype-cli.yml
  title: ''
  type: CLI
  url: cli/quintype-cli.yml
- group: auth
  href: https://artifacts.apis.io/quintype/authentication/quintype-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quintype-authentication.yml
- group: other
  href: https://artifacts.apis.io/quintype/hosts/quintype-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/quintype-hosts.yml
- group: other
  href: https://artifacts.apis.io/quintype/vendors/quintype-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/quintype-vendors.yml
- group: build
  href: https://artifacts.apis.io/quintype/packages/quintype-packages.yml
  title: ''
  type: SDKs
  url: packages/quintype-packages.yml
- group: build
  href: https://artifacts.apis.io/quintype/packages/quintype-packages.yml
  title: ''
  type: Packages
  url: packages/quintype-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quintype.com/terms
- group: operate
  href: https://help.quintype.com/
  title: ''
  type: Support
  url: https://help.quintype.com/?_gl=1*1ve6kls*_gcl_au*MTQ5MzQ3MDc4OC4xNjg2MjkwMTI5
- group: operate
  title: ''
  type: StatusPage
  url: https://status.quintype.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.quintype.com/thank-you/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quintype.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://blog.quintype.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.quintype.com/en_US/users-and-profile/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developers.quintype.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quintype
- group: auth
  href: https://artifacts.apis.io/quintype/security/quintype-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quintype-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.quintype.com
coverage:
  checked: '2026-12-20'
  detail: Documentation site is a JavaScript‑rendered support portal with no machine‑readable OpenAPI spec discovered.
  evidence:
  - status: 200
    url: https://help.quintype.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-20'
description: Quintype is a leading AI‑powered digital experience platform (DXP) that empowers news and media publishers to create, distribute and monetise their content. It offers a flexible CMS, personalization, analytics and monetisation tools, helping newsrooms deliver engaging digital experiences across web, mobile and emerging channels.
layout: provider
modified: '2026-12-20'
name: Quintype
nav: Providers
network: true
overview: 'Quintype is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CMS, Media, Publishing, and Artificial Intelligence.


  The Quintype catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Quintype''s developer surface includes CLI, authentication, support, signup flow, engineering blog, getting-started guide, documentation, and 11 more developer resources.'
random_paper: 15
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 34.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.17
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 44.6
    operational_transparency: 26.2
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
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Quintype Authentication
  slug: quintype-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Quintype Domain Security
  slug: quintype-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quintype
tags:
- Company
- CMS
- Media
- Publishing
- Artificial Intelligence
website: https://www.quintype.com
---
