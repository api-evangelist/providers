---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.judysecurity.ai/
- group: operate
  title: ''
  type: Support
  url: https://www.judysecurity.ai/support
- group: company
  title: ''
  type: Blog
  url: https://www.judysecurity.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.judysecurity.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.judysecurity.ai/guides/judy-security-standard-terms-and-conditions
- group: start
  title: ''
  type: Login
  url: https://portal.judysecurity.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.judysecurity.ai/
- group: design
  href: https://artifacts.apis.io/aadyasecurity/lifecycle/aadyasecurity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aadyasecurity-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/aadyasecurity/plans/aadyasecurity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aadyasecurity-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aadyasecurity/rate-limits/aadyasecurity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aadyasecurity-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/aadyasecurity/llms/aadyasecurity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aadyasecurity-llms.txt
- group: auth
  href: https://artifacts.apis.io/aadyasecurity/security/aadyasecurity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aadyasecurity-domain-security.yml
- group: other
  href: https://artifacts.apis.io/aadyasecurity/privacy/aadyasecurity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aadyasecurity-privacy-policy.yml
coverage:
  checked: '2026-09-05'
  detail: AaDya Security ships as Judy Security and runs a customer portal, a Kiflo partner portal and an Atlassian Statuspage, but no developer program of any kind - www.judysecurity.ai/openapi.json, /swagger.json, /api-docs, /docs and /llms.txt all 404 against the Webflow site, the same paths on portal.judysecurity.ai and dns.judysecurity.ai return only SPA shells, the two "API integration" guides it publishes document ConnectWise's and Autotask's APIs rather than its own, and there is no GitHub organization under any aadya/judy spelling.
  evidence:
  - status: 404
    url: https://www.judysecurity.ai/openapi.json
  - status: 404
    url: https://www.judysecurity.ai/api-docs
  - status: 404
    url: https://www.judysecurity.ai/llms.txt
  - status: 404
    url: https://portal.judysecurity.ai/openapi.json
  - status: 404
    url: https://api.github.com/orgs/judysecurity
  - status: 200
    url: https://www.judysecurity.ai/guides
  reason: no-developer-program
  state: none
created: '2026-09-05'
description: AaDya Security, founded in 2019 by Raffaele Mautone and rebranded in 2023 around its product as Judy Security, sells an all-in-one AI-driven cybersecurity platform to small and midsize businesses, schools, non-profits and public-sector buyers, almost entirely through MSP and MSSP partners. The Judy platform bundles endpoint detection and response, DNS filtering, a password manager, a cloud SIEM and XDR ("Blue Team"), automated compliance management and reporting, secure and passwordless authentication, and security awareness training behind a single Control Center. The company publishes no developer program, no public API reference and no machine-readable API contract; its documented API surface is outbound only - configuration guides for pushing Judy Portal tickets into ConnectWise PSA and Datto Autotask using those vendors' APIs. It does operate a public Atlassian Statuspage for the platform.
image: https://cdn.prod.website-files.com/65f9c8c42e34897f931cc72d/66c78770b6ff7f165eb5ef33_Favicon.png
layout: provider
modified: '2026-09-05'
name: AaDya Security (Judy Security)
nav: Providers
network: true
overview: 'AaDya Security (Judy Security) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Endpoint Detection and Response, and SIEM.


  AaDya Security (Judy Security)''s developer surface includes support, engineering blog, and 11 more developer resources.'
plans:
- name: AaDya Security (Judy Security) Plans Pricing
  plan_count: 0
  slug: aadyasecurity-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: AaDya Security (Judy Security) Rate Limits
  slug: aadyasecurity-rate-limits
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.75
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 15.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aadyasecurity/aadyasecurity-2026-10-11T092339.png
security:
- kind: domain-security
  name: AaDya Security (Judy Security) Domain Security
  slug: aadyasecurity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aadyasecurity
tags:
- Company
- Security
- Cybersecurity
- Endpoint Detection and Response
- SIEM
- DNS Filtering
- Password Management
- Compliance
- Security Awareness Training
- Managed Service Providers
- Small Business
website: https://www.judysecurity.ai/
---
