---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Feedback and voting API documented at Featurevote docs.
  name: Featurevote API
  slug: featurevote-api
artifact_total: 4
asyncapis:
- description: ''
  name: Featurevote App Webhooks
  slug: featurevote-app-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/featurevote-app/plans/featurevote-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/featurevote-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/featurevote-app/asyncapi/featurevote-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/featurevote-app-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/featurevote-app/llms/featurevote-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/featurevote-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/featurevote-app/well-known/featurevote-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/featurevote-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/featurevote-app/hosts/featurevote-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/featurevote-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/featurevote-app/vendors/featurevote-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/featurevote-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://featurevote.app/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.featurevote.app/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.featurevote.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://featurevote.app/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://featurevote.app/auth/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://featurevote.app/docs/guides/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://featurevote.app/docs/getting-started/getting-started
- group: auth
  href: https://artifacts.apis.io/featurevote-app/security/featurevote-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/featurevote-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://featurevote.app/
- group: docs
  title: ''
  type: Documentation
  url: https://featurevote.app/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://featurevote.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://featurevote.app/blog
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://featurevote.app/api/mcp
  - status: 401
    url: https://acme-demo.featurevote.app/api/mcp
  - status: 401
    url: https://api.featurevote.app/api/mcp
  - status: 401
    url: https://app.featurevote.app/api/mcp
  - status: 401
    url: https://blog.featurevote.app/api/mcp
  - status: 200
    url: https://featurevote.app/
  reason: partner-login
  state: gated
created: '2026-11-07'
description: Featurevote.app is a user feedback, voting and research platform based in Gothenburg, Sweden. It enables teams to collect user feedback, prioritize features through voting, and share progress via a public roadmap. The service offers feedback boards, conversations, and research tools in one workspace, helping product teams stay close to their users and make data‑driven decisions.
image: https://featurevote.app/en/opengraph-image-1whf76?eae59ed315f6668f
layout: provider
modified: '2026-11-07'
name: Featurevote
nav: Providers
network: true
overview: 'Featurevote is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Feedback, Voting, Software-as-a-Service, Product Management, and Feature Prioritization.


  The Featurevote catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Featurevote''s developer surface includes support, changelog, getting-started guide, documentation, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Featurevote Plans Pricing
  plan_count: 4
  slug: featurevote-app-plans-pricing
random_paper: 0
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 38.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.09
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 39.1
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Featurevote Domain Security
  slug: featurevote-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: featurevote-app
tags:
- Feedback
- Voting
- Software-as-a-Service
- Product Management
- Feature Prioritization
website: https://featurevote.app/
---
