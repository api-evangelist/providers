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
- description: Fogbender provides a messaging widget API documented at https://fogbender.com/docs. No machine‑readable contract (OpenAPI/GraphQL/etc.) was found.
  name: Fogbender API
  slug: fogbender-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/fogbender/conformance/fogbender-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fogbender-conformance.yml
- group: other
  href: https://artifacts.apis.io/fogbender/hosts/fogbender-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fogbender-hosts.yml
- group: other
  href: https://artifacts.apis.io/fogbender/vendors/fogbender-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fogbender-vendors.yml
- group: build
  href: https://artifacts.apis.io/fogbender/packages/fogbender-packages.yml
  title: ''
  type: SDKs
  url: packages/fogbender-packages.yml
- group: build
  href: https://artifacts.apis.io/fogbender/packages/fogbender-packages.yml
  title: ''
  type: Packages
  url: packages/fogbender-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://github.com/fogbender/legal/blob/master/terms-of-service.txt
- group: auth
  title: ''
  type: Security
  url: https://fogbender.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://github.com/fogbender/legal/blob/master/privacy-policy.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://fogbender.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://fogbender.com/docs
- group: company
  title: ''
  type: Blog
  url: https://fogbender.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://fogbender.com/docs/start-here/getting-started
- group: auth
  href: https://artifacts.apis.io/fogbender/security/fogbender-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fogbender-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fogbender.com
coverage:
  checked: '2026-12-16'
  detail: Docs are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://fogbender.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: Fogbender provides an embeddable team messaging widget designed for B2B customer support. The platform enables businesses to integrate real‑time chat directly into their product, allowing support agents to collaborate with customers across multiple channels. It focuses on secure, scalable communication, offering features such as message threading, file sharing, and analytics to improve support efficiency. Fogbender aims to replace traditional ticketing systems with a conversational experience that can be customized to match brand identity and workflow requirements.
image: https://fogbender.com/_astro/social.C1VfqCj7.jpg
layout: provider
modified: '2026-12-16'
name: Fogbender
nav: Providers
network: true
overview: 'Fogbender is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Messaging, Customer Service, B2B, and Widgets.


  Fogbender''s developer surface includes pricing, documentation, engineering blog, getting-started guide, and 10 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    base: 20.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.27
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 21.3
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fogbender Domain Security
  slug: fogbender-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fogbender
tags:
- Company
- Messaging
- Customer Service
- B2B
- Widgets
- Chat
website: https://fogbender.com
---
