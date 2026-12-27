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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation not publicly available; no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing known hosts and documentation links.
  name: GetReal Security API
  slug: getreal-security-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/getreal-security/llms/getreal-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getreal-security-llms.txt
- group: agent
  href: https://artifacts.apis.io/getreal-security/well-known/getreal-security-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getreal-security-well-known.yml
- group: other
  href: https://artifacts.apis.io/getreal-security/hosts/getreal-security-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getreal-security-hosts.yml
- group: other
  href: https://artifacts.apis.io/getreal-security/vendors/getreal-security-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getreal-security-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getrealsecurity.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://support.getrealsecurity.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getrealsecurity.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.getrealsecurity.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.getrealsecurity.com/team/tom-cross
- group: company
  title: ''
  type: Blog
  url: https://www.getrealsecurity.com/blog
- group: auth
  href: https://artifacts.apis.io/getreal-security/security/getreal-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getreal-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getrealsecurity.com/
coverage:
  checked: '2026-12-03'
  detail: Main website returns HTML rendered by JavaScript, and no machine‑readable API spec could be located despite probing typical OpenAPI endpoints.
  evidence:
  - status: 200
    url: https://www.getrealsecurity.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: GetReal Security provides AI‑driven identity verification and deep‑fake detection solutions for enterprises. Their platform protects hiring pipelines, help‑desk credential resets, contact‑center interactions, and executive communications from synthetic fraud and impersonation attacks. By combining biometric analysis, voice‑liveness checks, and continuous threat intelligence, GetReal helps organizations enforce zero‑trust principles and prevent costly social engineering breaches.
image: https://cdn.prod.website-files.com/6aea3288ba90d322d891d0b0/6b047fe82ad280a672b5e3c9_GetReal%20OpenGraph%20image.png
layout: provider
modified: '2026-12-02'
name: GetReal Security
nav: Providers
network: true
overview: 'GetReal Security is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Identity Verification, Deepfake Detection, AI Security, Enterprise Saas, and Fraud Prevention.


  GetReal Security''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 17.9
      score: 15.7
      weight: 0.15
    base: 11.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getreal-security/getreal-security-2026-12-08T212225.png
security:
- kind: domain-security
  name: GetReal Security Domain Security
  slug: getreal-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getreal-security
tags:
- Identity Verification
- Deepfake Detection
- AI Security
- Enterprise Saas
- Fraud Prevention
website: https://www.getrealsecurity.com/
---
