---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
  score: 25.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Globe Teleservices CPaaS+ platform, covering messaging, voice, and AI features.
  name: CPaaS+ API
  slug: cpaas-api
artifact_total: 4
asyncapis:
- description: ''
  name: Globeteleservices Com Webhooks
  slug: globeteleservices-com-webhooks
common:
- group: design
  href: https://artifacts.apis.io/globeteleservices-com/asyncapi/globeteleservices-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/globeteleservices-com-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/globeteleservices-com/authentication/globeteleservices-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/globeteleservices-com-authentication.yml
- group: other
  href: https://artifacts.apis.io/globeteleservices-com/a2a/globeteleservices-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/globeteleservices-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/globeteleservices-com/well-known/globeteleservices-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/globeteleservices-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/globeteleservices-com/hosts/globeteleservices-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/globeteleservices-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/globeteleservices-com/vendors/globeteleservices-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/globeteleservices-com-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://globeteleservices.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://globeteleservices.mintlify.site/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.mintlify.site/llms.txt
- group: auth
  href: https://artifacts.apis.io/globeteleservices-com/security/globeteleservices-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/globeteleservices-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://globeteleservices.com
- group: docs
  title: ''
  type: Documentation
  url: https://globeteleservices.mintlify.site/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://globeteleservices.com/terms-and-services.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://globeteleservices.com/privacy-policy.php
coverage:
  checked: '2026-11-24'
  detail: The only OpenAPI spec found describes a sample Plant Store API, not Globe Teleservices, so no owned contract is available.
  evidence:
  - status: 200
    url: https://apidocs.mintlify.app/api-reference/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Globe Teleservices Pte. Limited provides a comprehensive CPaaS platform, GTS CPaaS+, that enables enterprises to integrate SMS, WhatsApp, RCS, email, voice, Messenger, and web chat. Their solutions include flow builder tools, AI-driven chatbots, live agent support, multi-channel OTP verification, and network APIs, empowering seamless communication across travel, finance, and enterprise sectors.
layout: provider
modified: '2026-11-24'
name: Globe Teleservices Pte. Limited
nav: Providers
network: true
overview: 'Globe Teleservices Pte. Limited is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CPaaS, Messaging, Voice, and Artificial Intelligence.


  The Globe Teleservices Pte. Limited catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Globe Teleservices Pte. Limited''s developer surface includes authentication, engineering blog, getting-started guide, API reference, documentation, and 9 more developer resources.'
random_paper: 19
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 20.4
      score: 13.1
      weight: 0.15
    base: 27.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.72
  coverage:
    artifact_dirs: 12
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 41.9
    discoverability: 53.6
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/globeteleservices-com/globeteleservices-com-2026-12-08T212537.png
security:
- kind: authentication
  name: Globe Teleservices Pte. Limited Authentication
  slug: globeteleservices-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Globe Teleservices Pte. Limited Domain Security
  slug: globeteleservices-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: globeteleservices-com
tags:
- Company
- CPaaS
- Messaging
- Voice
- Artificial Intelligence
website: https://globeteleservices.com
---
