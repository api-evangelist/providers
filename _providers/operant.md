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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://operant.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.operant.ai
- group: company
  title: ''
  type: Blog
  url: https://www.operant.ai/art-kubed
- group: commercial
  title: ''
  type: Pricing
  url: https://www.operant.ai/platform/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.operant.ai/platform/start-now
- group: start
  title: ''
  type: Login
  url: https://app.operant.ai/
- group: operate
  title: ''
  type: Support
  url: https://www.operant.ai/company/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OperantAI
- group: operate
  title: ''
  type: StatusPage
  url: https://operant.statuspage.io/
- group: auth
  href: https://artifacts.apis.io/operant/security/operant-trust-center.yml
  title: ''
  type: Compliance
  url: security/operant-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/operant/security/operant-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/operant-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/operant/security/operant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/operant-domain-security.yml
- group: design
  href: https://artifacts.apis.io/operant/lifecycle/operant-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/operant-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/operant/compliance/operant-compliance.yml
  title: ''
  type: Attestations
  url: compliance/operant-compliance.yml
created: '2026-07-17'
description: Operant AI is a San Francisco-based runtime security company (founded 2021, backed by Felicis) that protects cloud and AI applications with real-time, Kubernetes-native "3D Runtime Defense" — discovery, detection, and defense across APIs, services, LLMs, and agents. Its platform delivers automatic API discovery and catalogs, API-to-API microsegmentation, protocol-specific authentication/authorization, traffic rate limiting, inline auto-redaction of sensitive/PII data, and OWASP/MITRE guardrails that block a majority of the OWASP Top 10 threats. Product lines include Agent Protector, Endpoint Protector, AI Gatekeeper, an MCP Gateway, and Cloud Application Detection and Response (CADR). Operant is SOC 2 Type II compliant and publishes open-source tooling such as Woodpecker (red teaming for AI and cloud).
image: https://cdn.prod.website-files.com/679016dc377b83ff1bad1fd4/6790179d12a457a36ea38e03_Operant%20-%20Zen%20Favicon.png
layout: provider
modified: '2026-07-20'
name: Operant
nav: Providers
network: true
overview: 'Operant is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, API Security, AI Security, and Runtime Security.


  Operant''s developer surface includes documentation, engineering blog, pricing, signup flow, support, and 9 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 16.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.59
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/operant/operant-2026-08-07T190710.png
security:
- kind: domain-security
  name: Operant Domain Security
  slug: operant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Operant Trust Center
  slug: operant-trust-center
  summary_line: SOC 2 Type II
slug: operant
tags:
- Company
- Security
- API Security
- AI Security
- Runtime Security
- Cloud Security
- Kubernetes
- AI Agents
- CADR
- Detection and Response
website: https://operant.ai
---
