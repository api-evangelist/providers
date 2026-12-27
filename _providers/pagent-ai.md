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
    idempotency: documented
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
  score: 21.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for pagent.ai platform providing AI-driven A/B testing and personalization.
  name: pagent.ai API
  slug: pagentai-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/pagent-ai/changelog/pagent-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pagent-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/pagent-ai/conventions/pagent-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pagent-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/pagent-ai/conventions/pagent-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pagent-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pagent-ai/authentication/pagent-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pagent-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/pagent-ai/llms/pagent-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pagent-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/pagent-ai/well-known/pagent-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pagent-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/pagent-ai/hosts/pagent-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pagent-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/pagent-ai/vendors/pagent-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pagent-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.pagent.ai/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.pagent.ai/changelog
- group: auth
  href: https://artifacts.apis.io/pagent-ai/security/pagent-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pagent-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pagent.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pagent.ai/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.pagent.ai/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pagent.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.pagent.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pagent.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pagent.ai/terms
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discoverable despite documented API reference.
  evidence:
  - status: 0
    url: https://api.pagent.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: pagent.ai provides an AI-driven agent for A/B testing and personalization, helping e‑commerce teams run conversion experiments, personalize content, and optimize ad performance. The platform discovers visitor drop‑offs, builds tests that match shop designs, and runs them to actionable results, offering a demo and free trial. Used by brands like Pixum, it aims to simplify experimentation and increase conversion rates.
image: https://www.pagent.ai/opengraph.jpg
layout: provider
modified: '2026-11-20'
name: pagent.ai
nav: Providers
network: true
overview: 'pagent.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, A/B Testing, Personalization, and E-Commerce.


  pagent.ai''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, engineering blog, and 12 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 22.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.52
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.5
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
- kind: authentication
  name: pagent.ai Authentication
  slug: pagent-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: pagent.ai Domain Security
  slug: pagent-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pagent-ai
tags:
- Company
- Artificial Intelligence
- A/B Testing
- Personalization
- E-Commerce
website: https://www.pagent.ai/
---
