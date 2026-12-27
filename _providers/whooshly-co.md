---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Whooshly campaign link kit, covering endpoints for link creation, QR codes, UTM building, and analytics.
  name: Whooshly API
  slug: whooshly-api
artifact_total: 6
asyncapis:
- description: ''
  name: Whooshly Co Webhooks
  slug: whooshly-co-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/whooshly-co/plans/whooshly-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whooshly-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/whooshly-co/asyncapi/whooshly-co-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/whooshly-co-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/whooshly-co/authentication/whooshly-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whooshly-co-authentication.yml
- group: agent
  href: https://artifacts.apis.io/whooshly-co/llms/whooshly-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whooshly-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/whooshly-co/well-known/whooshly-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/whooshly-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/whooshly-co/hosts/whooshly-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whooshly-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/whooshly-co/vendors/whooshly-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/whooshly-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whooshly.co/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://whooshly.co/status
- group: auth
  title: ''
  type: Security
  url: https://whooshly.co/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whooshly.co/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://whooshly.co/docs
- group: company
  title: ''
  type: Blog
  url: https://whooshly.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://whooshly.co/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://whooshly.co/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/whooshly-co/security/whooshly-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/whooshly-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/whooshly-co/security/whooshly-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whooshly-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whooshly.co/
coverage:
  checked: '2026-11-28'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://whooshly.co/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Whooshly provides an all‑in‑one campaign link kit that lets users create short links, dynamic QR codes, UTM builders, digital cards, link‑in‑bio pages, landing pages, and event pages, all powered by a fast redirect engine. The toolkit is sold as a one‑time purchase, giving lifetime ownership without recurring fees. It supports multiple languages and integrates with platforms like WordPress, npm, Google Tag Manager, and Framer, offering a versatile solution for marketers and developers to manage and track campaign links efficiently.
image: https://whooshly.co/og/home.jpg
layout: provider
modified: '2026-11-28'
name: Whooshly
nav: Providers
network: true
overview: 'Whooshly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Link Shortener, QR Codes, and UTMBuilder.


  The Whooshly catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Whooshly''s developer surface includes authentication, documentation, engineering blog, pricing, getting-started guide, and 13 more developer resources.'
plans:
- name: Whooshly Plans Pricing
  plan_count: 4
  slug: whooshly-co-plans-pricing
random_paper: 28
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 15.1
      score: 25.2
      weight: 0.15
    base: 37.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.93
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Whooshly Authentication
  slug: whooshly-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Whooshly Domain Security
  slug: whooshly-co-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Whooshly Vulnerability Disclosure
  slug: whooshly-co-vulnerability-disclosure
  summary_line: no policy recorded
slug: whooshly-co
tags:
- Company
- Marketing
- Link Shortener
- QR Codes
- UTMBuilder
website: https://whooshly.co/
---
