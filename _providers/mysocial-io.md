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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Mysocial provides a developer portal for integrations, but no public machine‑readable API specification was found.
  name: Mysocial API
  slug: mysocial-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/mysocial-io/plans/mysocial-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mysocial-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mysocial-io/llms/mysocial-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mysocial-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/mysocial-io/well-known/mysocial-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mysocial-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mysocial-io/hosts/mysocial-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mysocial-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/mysocial-io/vendors/mysocial-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mysocial-io-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://mysocial.io/support/
- group: company
  title: ''
  type: Newsroom
  url: https://mysocial.io/partnerships/media/
- group: auth
  href: https://artifacts.apis.io/mysocial-io/security/mysocial-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mysocial-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mysocial.io/
- group: company
  title: ''
  type: Blog
  url: https://mysocial.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://mysocial.io/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mysocial.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mysocial.io/privacy-policy/
- group: other
  title: ''
  type: CookiesPolicy
  url: https://mysocial.io/cookies-policy/
- group: agent
  title: ''
  type: llms
  url: https://mysocial.io/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://mysocial.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://mysocial.io/pricing/
coverage:
  checked: '2026-11-18'
  detail: No public OpenAPI, AsyncAPI, GraphQL, or MCP spec could be retrieved from the provider's hosts.
  evidence:
  - status: 0
    url: https://api.mysocial.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Mysocial is a social media analytics and content intelligence platform that helps creators, brands, and agencies understand and leverage their social media presence. It offers features such as content memory, performance analytics, outlier detection, idea management, partnership discovery, and AI‑powered smartlinks. Users can connect the platform to AI models like Claude or ChatGPT via the Mysocial MCP, enabling automated insights and workflow automation. The service includes tiered pricing plans for creators and teams, with options for memory, professional, and intelligence tiers, and provides a media kit, partnership CRM, and a developer portal for integrations.
image: https://mysocial.io/images/social/home-v2.jpg
layout: provider
modified: '2026-11-18'
name: Mysocial
nav: Providers
network: true
overview: 'Mysocial is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Analytics, Content Intelligence, Creator Tools, and AI Integration.


  Mysocial''s developer surface includes support, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Mysocial Plans Pricing
  plan_count: 6
  slug: mysocial-io-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 18.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.08
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mysocial Domain Security
  slug: mysocial-io-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: mysocial-io
tags:
- Social Media
- Analytics
- Content Intelligence
- Creator Tools
- AI Integration
website: https://mysocial.io/
---
