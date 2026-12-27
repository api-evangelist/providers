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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/webanatomy-ai/llms/webanatomy-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webanatomy-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/webanatomy-ai/hosts/webanatomy-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/webanatomy-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/webanatomy-ai/vendors/webanatomy-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/webanatomy-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/webanatomy-ai/security/webanatomy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webanatomy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.webanatomy.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.webanatomy.ai/reference/tools
- group: company
  title: ''
  type: Blog
  url: https://www.webanatomy.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.webanatomy.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.webanatomy.ai/quickstart
- group: start
  title: ''
  type: Login
  url: https://www.webanatomy.ai/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.webanatomy.ai/best-landing-pages/sections/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.webanatomy.ai/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.webanatomy.ai/signup-page-examples
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.webanatomy.ai/terms
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.webanatomy.ai/best-landing-pages/sections/trust
coverage:
  checked: '2026-11-28'
  detail: Documentation pages are HTML without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://docs.webanatomy.ai/reference/tools
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Web Anatomy provides AI‑enhanced SEO, CRO and digital marketing services, helping businesses rethink website operations with AI‑driven content, analytics and automation. Their platform offers tools such as a landing‑page analyzer, free SEO audits, and a suite of agency services across SEO, content, programmatic ads and CRO, targeting sectors like SaaS, fintech, e‑commerce and travel.
image: https://www.webanatomy.ai/_next/static/immutable/media/OG-EN.2j04j7dt5j-ma.png
layout: provider
modified: '2026-11-28'
name: Web Anatomy
nav: Providers
network: true
overview: 'Web Anatomy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SEO, CRO, Artificial Intelligence, and Digital Marketing.


  Web Anatomy''s developer surface includes API reference, engineering blog, documentation, getting-started guide, pricing, signup flow, and 9 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 20.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.98
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 55.4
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Web Anatomy Domain Security
  slug: webanatomy-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: webanatomy-ai
tags:
- Company
- SEO
- CRO
- Artificial Intelligence
- Digital Marketing
website: https://www.webanatomy.ai/
---
