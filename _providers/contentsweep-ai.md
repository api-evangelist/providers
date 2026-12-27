---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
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
    auth_clarity: false
    cli: false
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 11.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Content Sweep offers an API (MCP endpoint) for scanning and monitoring content.
  name: Content Sweep API
  slug: content-sweep-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/contentsweep-ai/mcp/contentsweep-ai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/contentsweep-ai-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/contentsweep-ai/plans/contentsweep-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/contentsweep-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/contentsweep-ai/llms/contentsweep-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/contentsweep-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/contentsweep-ai/hosts/contentsweep-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/contentsweep-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/contentsweep-ai/vendors/contentsweep-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/contentsweep-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://contentsweep.ai/login
- group: auth
  href: https://artifacts.apis.io/contentsweep-ai/security/contentsweep-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contentsweep-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://contentsweep.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://contentsweep.ai/resources
- group: commercial
  title: ''
  type: Pricing
  url: https://contentsweep.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://contentsweep.ai/signup
- group: operate
  title: ''
  type: Support
  url: https://contentsweep.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://contentsweep.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://contentsweep.ai/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/contentsweep-ai/terms/contentsweep-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/contentsweep-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/contentsweep-ai/privacy/contentsweep-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/contentsweep-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/contentsweep-ai/eligibility/contentsweep-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/contentsweep-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/contentsweep-ai/data-license/contentsweep-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/contentsweep-ai-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec was found despite probing common spec locations.
  evidence:
  - status: 404
    url: https://contentsweep.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Adult creator content protection and leaked-content help. Sweep will find leaked content and remove it on your behalf. Content protection for adult creators starts with a private possible-match count and careful review before any DMCA takedown request. The service offers a free scan, ongoing monitoring, unlimited takedown requests, delisting notices, and 24/7 availability. Pricing is a clear $40 per month. The platform includes resources, FAQ, and support for independent creators.
image: https://contentsweep.ai/brand/sweep-social-card.png
layout: provider
modified: '2026-10-29'
name: contentsweep-ai
nav: Providers
network: true
overview: 'contentsweep-ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Adult-Content-Protection, DMCA, Content Monitoring, and Privacy.


  contentsweep-ai''s developer surface includes documentation, pricing, getting-started guide, support, and 14 more developer resources.'
plans:
- name: contentsweep-ai Plans Pricing
  plan_count: 1
  slug: contentsweep-ai-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: contentsweep-ai Rate Limits
  slug: contentsweep-ai-rate-limits
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 24.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.17
  coverage:
    artifact_dirs: 26
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.2
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/contentsweep-ai/contentsweep-ai-2026-11-03T125201.png
security:
- kind: authentication
  name: contentsweep-ai Authentication
  slug: contentsweep-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: contentsweep-ai Domain Security
  slug: contentsweep-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: contentsweep-ai
tags:
- Company
- Adult-Content-Protection
- DMCA
- Content Monitoring
- Privacy
website: https://contentsweep.ai/
---
