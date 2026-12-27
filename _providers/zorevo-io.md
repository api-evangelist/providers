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
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/zorevo-io/plans/zorevo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zorevo-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/zorevo-io/llms/zorevo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zorevo-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/zorevo-io/well-known/zorevo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zorevo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/zorevo-io/hosts/zorevo-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zorevo-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/zorevo-io/vendors/zorevo-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zorevo-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zorevo-io/security/zorevo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zorevo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zorevo.io/
- group: company
  title: ''
  type: Blog
  url: https://zorevo.io/blog
- group: start
  title: ''
  type: Login
  url: https://app.zorevo.io/login
- group: commercial
  title: ''
  type: Pricing
  url: https://zorevo.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zorevo.io/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://app.zorevo.io/register
- group: operate
  title: ''
  type: StatusPage
  url: https://zorevo.io/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zorevo.io/terms-of-service
coverage:
  checked: '2026-11-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the API host or docs host.
  evidence:
  - status: 0
    url: https://api.zorevo.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: Zorevo provides a platform for managing and analyzing social media content, offering tools for scheduling, analytics, and community engagement. The service includes a web dashboard and mobile apps, enabling users to plan posts, track performance metrics, and interact with audiences across multiple channels. Zorevo emphasizes data privacy and security, complying with relevant regulations, and supports integrations with popular marketing tools.
image: https://zorevo.io/social-preview.png
layout: provider
modified: '2026-11-29'
name: Zorevo
nav: Providers
network: true
overview: 'Zorevo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Media, Analytics, Scheduling, and Community Engagement.


  Zorevo''s developer surface includes engineering blog, pricing, signup flow, and 11 more developer resources.'
plans:
- name: Zorevo Plans Pricing
  plan_count: 5
  slug: zorevo-io-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 20.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.21
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zorevo Domain Security
  slug: zorevo-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zorevo-io
tags:
- Company
- Social Media
- Analytics
- Scheduling
- Community Engagement
- Privacy
website: https://zorevo.io/
---
