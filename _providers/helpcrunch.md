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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic interface for HelpCrunch allowing control of customers, chats, messages and more. Documented at the REST API reference page.
  name: HelpCrunch REST API
  slug: helpcrunch-rest-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/helpcrunch/hosts/helpcrunch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helpcrunch-hosts.yml
- group: other
  href: https://artifacts.apis.io/helpcrunch/vendors/helpcrunch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helpcrunch-vendors.yml
- group: build
  href: https://artifacts.apis.io/helpcrunch/packages/helpcrunch-packages.yml
  title: ''
  type: SDKs
  url: packages/helpcrunch-packages.yml
- group: build
  href: https://artifacts.apis.io/helpcrunch/packages/helpcrunch-packages.yml
  title: ''
  type: Packages
  url: packages/helpcrunch-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://helpcrunch.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/helpcrunch
- group: auth
  href: https://artifacts.apis.io/helpcrunch/security/helpcrunch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helpcrunch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://helpcrunch.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.helpcrunch.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.helpcrunch.com/en/rest-api-v1
- group: start
  title: ''
  type: GettingStarted
  url: https://helpcrunch.com/signup.html
- group: company
  title: ''
  type: Blog
  url: https://helpcrunch.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://helpcrunch.com/pricing.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://helpcrunch.com/terms-of-service.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://helpcrunch.com/privacy-policy.html
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://helpcrunch.com
  - status: 403
    url: https://equityzen.com/company/helpcrunch
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: HelpCrunch provides a customer communication platform offering live chat, chatbot, shared inbox, knowledge base, email marketing, and mobile SDKs. It enables businesses to engage with customers in real time, automate responses with AI, and integrate multiple channels into a unified support system. The platform supports lead generation, sales, and customer support use cases, with features like unlimited contacts, customizable popups, and robust analytics.
image: https://helpcrunch.com/img/social-images/en/homepage.webp
layout: provider
modified: '2026-12-03'
name: Helpcrunch
nav: Providers
network: true
overview: 'Helpcrunch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Customer Communication, Live Chat, Chatbots, Help Desk, and Software-as-a-Service.


  Helpcrunch''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, and 10 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 17.9
      score: 10.7
      weight: 0.15
    base: 19.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.97
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 58.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/helpcrunch/helpcrunch-2026-12-08T214317.png
security:
- kind: domain-security
  name: Helpcrunch Domain Security
  slug: helpcrunch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: helpcrunch
tags:
- Customer Communication
- Live Chat
- Chatbots
- Help Desk
- Software-as-a-Service
website: https://helpcrunch.com
---
