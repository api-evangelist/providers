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
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/xorventa-ai/plans/xorventa-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xorventa-ai-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://xorventa.ai/security
- group: agent
  href: https://artifacts.apis.io/xorventa-ai/llms/xorventa-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xorventa-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/xorventa-ai/well-known/xorventa-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xorventa-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/xorventa-ai/well-known/xorventa-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xorventa-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/xorventa-ai/well-known/xorventa-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xorventa-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/xorventa-ai/hosts/xorventa-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xorventa-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/xorventa-ai/vendors/xorventa-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xorventa-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xorventa.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://xorventa.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xorventa.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://xorventa.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://account.xorventa.ai/login
- group: auth
  href: https://artifacts.apis.io/xorventa-ai/security/xorventa-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/xorventa-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/xorventa-ai/security/xorventa-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xorventa-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xorventa-ai/security/xorventa-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xorventa-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xorventa.ai/
coverage:
  checked: '2026-11-29'
  detail: Provider's website offers public docs but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 404
    url: https://api.xorventa.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Xorventa builds AI-powered tools that help small and medium-sized businesses manage their online presence, answer customer inquiries, and automate routine marketing tasks. Founded in June 2025, the Florida‑based company offers products such as Assist, Phone Assist, Social, SEO, and Persona, all designed to operate from approved business facts while giving users control over AI limits. Their platform integrates website, social media, and search optimization, aiming to free human time for creative work and strategic decisions.
image: https://xorventa.ai/brand/xorventa_og_light_1200x630.png
layout: provider
modified: '2026-11-28'
name: Xorventa
nav: Providers
network: true
overview: 'Xorventa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Small Business, Automation, and SEO.


  Xorventa''s developer surface includes pricing and 16 more developer resources.'
plans:
- name: Xorventa Plans Pricing
  plan_count: 3
  slug: xorventa-ai-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 22.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.95
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Xorventa Domain Security
  slug: xorventa-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Xorventa Vulnerability Disclosure
  slug: xorventa-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Xorventa Trust Center
  slug: xorventa-ai-trust-center
  summary_line: SOC 2, GDPR
slug: xorventa-ai
tags:
- Artificial Intelligence
- Marketing
- Small Business
- Automation
- SEO
website: https://xorventa.ai/
---
