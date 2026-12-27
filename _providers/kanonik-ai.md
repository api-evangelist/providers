---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Kanonik security compliance platform
  name: Kanonik API
  slug: api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/kanonik-ai/plans/kanonik-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kanonik-ai-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://kanonik.ai/trust
- group: auth
  href: https://artifacts.apis.io/kanonik-ai/authentication/kanonik-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kanonik-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/kanonik-ai/llms/kanonik-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kanonik-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/kanonik-ai/mcp/kanonik-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kanonik-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/kanonik-ai/well-known/kanonik-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kanonik-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/kanonik-ai/well-known/kanonik-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kanonik-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/kanonik-ai/hosts/kanonik-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kanonik-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/kanonik-ai/vendors/kanonik-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kanonik-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://kanonik.ai/blog/category/security/
- group: start
  title: ''
  type: Login
  url: https://dash.kanonik.ai/auth/login
- group: start
  title: ''
  type: GettingStarted
  url: https://kanonik.ai/docs/getting-started/getting-started-with-kanonik
- group: auth
  href: https://artifacts.apis.io/kanonik-ai/security/kanonik-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kanonik-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kanonik-ai/security/kanonik-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kanonik-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kanonik-ai/security/kanonik-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kanonik-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kanonik.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://kanonik.ai/docs/
- group: company
  title: ''
  type: Blog
  url: https://kanonik.ai/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kanonik.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kanonik.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://kanonik.ai/pricing
created: '2026-11-13'
description: Kanonik provides AI‑powered security compliance software that helps organizations achieve and maintain SOC 2, ISO 27001, NIST CSF 2.0 and GDPR compliance. Its platform automates policy drafting, audit evidence collection, and continuous monitoring, offering a 14‑day trial and integrations for auditors and consultants. The solution emphasizes data integrity, append‑only logs, and zero‑trust design.
image: https://kanonik.ai/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.kanonik.ai.
  name: Kanonik MCP Server
  slug: kanonik-ai-mcp-yml
modified: '2026-11-13'
name: Kanonik
nav: Providers
network: true
overview: 'Kanonik is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Compliance, Artificial Intelligence, Software-as-a-Service, and SOC 2.


  Kanonik''s developer surface includes authentication, getting-started guide, documentation, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: Kanonik Plans Pricing
  plan_count: 3
  slug: kanonik-ai-plans-pricing
random_paper: 34
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 30.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.84
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kanonik-ai/kanonik-ai-2026-12-08T222420.png
security:
- kind: authentication
  name: Kanonik Authentication
  slug: kanonik-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Kanonik Domain Security
  slug: kanonik-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kanonik Vulnerability Disclosure
  slug: kanonik-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Kanonik Trust Center
  slug: kanonik-ai-trust-center
  summary_line: FedRAMP, GDPR, FIPS 140
slug: kanonik-ai
tags:
- Security
- Compliance
- Artificial Intelligence
- Software-as-a-Service
- SOC 2
website: https://kanonik.ai/
---
