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
  band: agent-aware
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Kooga provides an agentic marketing platform with APIs for SEO, content creation, store management, and email marketing.
  name: Kooga API
  slug: kooga-api
artifact_total: 6
asyncapis:
- description: ''
  name: Kooga Io Webhooks
  slug: kooga-io-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/kooga-io/plans/kooga-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kooga-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kooga-io/asyncapi/kooga-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kooga-io-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/kooga-io/llms/kooga-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kooga-io-llms.txt
- group: other
  href: https://artifacts.apis.io/kooga-io/hosts/kooga-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kooga-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/kooga-io/vendors/kooga-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kooga-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://kooga.io/security
- group: start
  title: ''
  type: Login
  url: https://kooga.io/sign-in
- group: auth
  href: https://artifacts.apis.io/kooga-io/security/kooga-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kooga-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kooga-io/security/kooga-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kooga-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kooga-io/security/kooga-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kooga-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kooga.io/
- group: docs
  title: ''
  type: Documentation
  url: https://kooga.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://kooga.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://kooga.io/sign-up
- group: operate
  title: ''
  type: Support
  url: https://kooga.io/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://kooga.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kooga.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kooga.io/privacy-policy
coverage:
  checked: '2026-12-25'
  detail: Documentation is public but no OpenAPI or other machine‑readable spec was found on the API host.
  evidence:
  - status: 404
    url: https://api.kooga.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: Kooga provides an agentic marketing platform that automates SEO, content creation, chat, email, and store management for businesses. Its AI‑driven agents research, write, publish, and refresh articles, handle shopper inquiries, manage carts, and run email campaigns, all tied to revenue analytics. The platform offers a suite of products including SEO content, AI visibility, store agents, email marketing, and analytics, aimed at agencies and brands seeking autonomous marketing automation. Kooga also includes tools for keyword research, rank tracking, and AI‑assisted brand monitoring, delivering real‑time insights and automated actions to improve online presence and sales.
image: https://kooga.io/images/twitter-card.png
layout: provider
modified: '2026-12-25'
name: Kooga
nav: Providers
network: true
overview: 'Kooga is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Artificial Intelligence, Automation, and Software-as-a-Service.


  The Kooga catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Kooga''s developer surface includes documentation, API reference, getting-started guide, support, pricing, and 13 more developer resources.'
plans:
- name: Kooga Plans Pricing
  plan_count: 20
  slug: kooga-io-plans-pricing
random_paper: 30
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 38.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.62
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 16.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kooga Domain Security
  slug: kooga-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Kooga Vulnerability Disclosure
  slug: kooga-io-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Kooga Trust Center
  slug: kooga-io-trust-center
  summary_line: trust center published
slug: kooga-io
tags:
- Company
- Marketing
- Artificial Intelligence
- Automation
- Software-as-a-Service
website: https://kooga.io/
---
