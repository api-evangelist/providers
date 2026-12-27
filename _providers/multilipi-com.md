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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for MultiLipi platform, providing multilingual translation and SEO tools.
  name: MultiLipi API
  slug: multilipi-api
artifact_total: 3
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://multilipi.com/terms_and_conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://multilipi.com/privacy_policy
- group: commercial
  href: https://artifacts.apis.io/multilipi-com/plans/multilipi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/multilipi-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/multilipi-com/llms/multilipi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/multilipi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/multilipi-com/well-known/multilipi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/multilipi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/multilipi-com/hosts/multilipi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/multilipi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/multilipi-com/vendors/multilipi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/multilipi-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://dashboard.multilipi.com/auth/login
- group: auth
  href: https://artifacts.apis.io/multilipi-com/security/multilipi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/multilipi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://multilipi.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://multilipi.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://multilipi.com/blog
- group: operate
  title: ''
  type: Support
  url: https://multilipi.com/help
- group: operate
  title: ''
  type: Contact
  url: https://multilipi.com/contact-us
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: unreachable
    url: https://api.multilipi.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MultiLipi provides a multilingual GEO and website translation platform that leverages AI to create culturally-aware content, optimize for AI citation (GEO), and support over 120 languages. It offers integrations with major CMSs like WordPress, Shopify, Webflow, and provides tools such as word count, SEO analyzer, hreflang checker, and schema generator. The platform targets businesses seeking multilingual SEO, global reach, and AI-driven content visibility, with features like AI citation analytics, fast setup, and a dashboard for monitoring performance.
image: https://multilipi.com/MultiLip-Logo.png
layout: provider
modified: '2026-11-18'
name: MultiLipi
nav: Providers
network: true
overview: 'MultiLipi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Multilingual, SEO, Artificial Intelligence, Translation, and Geo.


  MultiLipi''s developer surface includes pricing, engineering blog, support, and 11 more developer resources.'
plans:
- name: MultiLipi Plans Pricing
  plan_count: 7
  slug: multilipi-com-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 20.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.02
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
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.0
  provenance:
    mcp: unknown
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
  name: MultiLipi Domain Security
  slug: multilipi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: multilipi-com
tags:
- Multilingual
- SEO
- Artificial Intelligence
- Translation
- Geo
website: https://multilipi.com/
---
