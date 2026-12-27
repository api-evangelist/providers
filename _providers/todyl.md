---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Todyl's External API is a path-versioned REST API served from https://api.todyl.com. Probing it unauthenticated returns Todyl's own JSON error envelope ({"error":{"code":"auth_missing_token","message"
  name: Todyl External API
  slug: todyl-external-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/todyl/rate-limits/todyl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/todyl-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/todyl/security/todyl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/todyl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.todyl.com/
- group: company
  title: ''
  type: Blog
  url: https://www.todyl.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.todyl.com/blog/rss.xml
- group: operate
  title: ''
  type: Support
  url: https://www.todyl.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.todyl.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.todyl.com/request-pricing
- group: start
  title: ''
  type: SignUp
  url: https://portal.todyl.com/session/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.todyl.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.todyl.com/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.todyl.com/system-description
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/todylcom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/todyl
- group: design
  href: https://artifacts.apis.io/todyl/conformance/todyl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/todyl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/todyl/llms/todyl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/todyl-llms.txt
- group: commercial
  href: https://artifacts.apis.io/todyl/plans/todyl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/todyl-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/todyl/terms/todyl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/todyl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/todyl/privacy/todyl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/todyl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/todyl/eligibility/todyl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/todyl-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/todyl/ai-preferences/todyl-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/todyl-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/todyl/data-license/todyl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/todyl-data-license.yml
coverage:
  checked: '2026-08-30'
  detail: Todyl runs a live production REST API at api.todyl.com, but the host authenticates EVERY path — /openapi.json, /v1/openapi.json and /.well-known/* all return 401 auth_missing_token — and the API reference itself is published only inside the customer knowledge base at support.todyl.com, whose root serves a Next.js sign-in page marked noindex/nofollow, so an integrator cannot read the contract before buying.
  evidence:
  - status: 401
    url: https://api.todyl.com/openapi.json
  - status: 401
    url: https://api.todyl.com/v1/devices
  - status: 200
    url: https://support.todyl.com/
  - status: 404
    url: https://www.todyl.com/developers
  reason: customer-only-docs
  state: gated
created: '2026-08-30'
description: Todyl is a Denver, Colorado cybersecurity company that sells a single-agent, cloud-native security platform to managed service providers, solution providers and internal IT teams. The Todyl Security Platform consolidates modules that are usually bought separately — SASE (Secure Access Service Edge, delivered over Todyl's Secure Global Network), Endpoint Security (EDR/NGAV), a cloud-native SIEM, MXDR (24x7 managed extended detection and response with a human SOC), GRC (governance, risk and compliance), and Security Automation playbooks — behind one agent and one multi-tenant portal. Todyl operates a live production REST API at https://api.todyl.com (path-versioned at /v1) that partners use to enumerate devices, deployment groups and billing data across their tenants, and it integrates with PSA/RMM tooling such as Autotask and ConnectWise. Access is authenticated with an External API token pair issued inside the Todyl portal; the API reference itself is published only in the customer-authenticated
  knowledge base, so no public OpenAPI, reference page or developer portal exists at the time of this profile.
image: https://cdn.prod.website-files.com/6961173a0b3c0ce2c689dccc/696157d64c5080ff6aff85a5_todyl-logo.svg
layout: provider
modified: '2026-08-30'
name: Todyl
nav: Providers
network: true
overview: 'Todyl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Security, Managed Service Providers, and SASE.


  Todyl''s developer surface includes engineering blog, support, pricing, signup flow, and 18 more developer resources.'
plans:
- name: Todyl Plans Pricing
  plan_count: 0
  slug: todyl-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Todyl Rate Limits
  slug: todyl-rate-limits
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    base: 23.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.09
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 25.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/todyl/todyl-2026-09-02T163839.png
security:
- kind: authentication
  name: Todyl Authentication
  slug: todyl-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Todyl Domain Security
  slug: todyl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: todyl
tags:
- Company
- Cybersecurity
- Security
- Managed Service Providers
- SASE
- SIEM
- Endpoint Security
- Managed Detection and Response
- Governance Risk and Compliance
- Zero Trust
- Networking
website: https://www.todyl.com/
---
