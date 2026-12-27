---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: iDonate provides a donation platform API documented on their website, but no machine‑readable contract was found.
  name: iDonate API
  slug: idonate-api
artifact_total: 3
asyncapis:
- description: ''
  name: Idonate Webhooks
  slug: idonate-webhooks
common:
- group: design
  href: https://artifacts.apis.io/idonate/asyncapi/idonate-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/idonate-webhooks.yml
- group: start
  href: https://artifacts.apis.io/idonate/sandbox/idonate-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/idonate-sandbox.yml
- group: design
  href: https://artifacts.apis.io/idonate/conformance/idonate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/idonate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/idonate/well-known/idonate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/idonate-well-known.yml
- group: other
  href: https://artifacts.apis.io/idonate/hosts/idonate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/idonate-hosts.yml
- group: other
  href: https://artifacts.apis.io/idonate/vendors/idonate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/idonate-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.idonate.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.idonate.com/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.idonate.com/release-notes
- group: start
  title: ''
  type: GettingStarted
  url: https://www.idonate.com/knowledge/getting-started-with-idonate
- group: auth
  href: https://artifacts.apis.io/idonate/security/idonate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/idonate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.idonate.com/
- group: company
  title: ''
  type: Blog
  url: https://www.idonate.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.idonate.com/pricing
- group: start
  title: ''
  type: Login
  url: https://login.idonate.com/u/login
coverage:
  checked: '2026-12-04'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract could be retrieved.
  evidence:
  - status: 404
    url: https://www.idonate.com/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: iDonate provides an online donation platform for nonprofits, offering customizable donation pages, pop‑up forms, embedded giving widgets, and a suite of tools such as A/B testing, recurring gift prompts, peer‑to‑peer campaigns, and detailed reporting. Their solution integrates with major payment processors, supports PCI compliance, and includes SDKs for developers to embed donation experiences directly into websites and apps. iDonate serves a wide range of mission‑driven organizations, from faith‑based groups to food banks, higher education institutions, and disaster relief efforts, helping them increase donor conversion and retention.
image: https://www.idonate.com/hubfs/donated-Jan-12-2026.png
layout: provider
modified: '2026-12-03'
name: iDonate
nav: Providers
network: true
overview: 'iDonate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Donations, Fundraising, Online Giving, Embedded Forms, and CRM Integration.


  The iDonate catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  iDonate''s developer surface includes sandbox, changelog, getting-started guide, engineering blog, pricing, and 10 more developer resources.'
random_paper: 20
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 31.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.72
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/idonate/idonate-2026-12-08T215850.png
security:
- kind: domain-security
  name: iDonate Domain Security
  slug: idonate-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: idonate
tags:
- Donations
- Fundraising
- Online Giving
- Embedded Forms
- CRM Integration
website: https://www.idonate.com/
---
