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
  band: human-only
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Sweet's MCP server connects an AI assistant (Claude, ChatGPT, Codex) or an in-house agent directly to the Sweet platform, giving it access to attacks and incidents, prioritized vulnerabilities, attack
  name: Sweet MCP Server
  slug: sweet-mcp-server
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/sweetsecurity/authentication/sweetsecurity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sweetsecurity-authentication.yml
- group: other
  href: https://artifacts.apis.io/sweetsecurity/hosts/sweetsecurity-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sweetsecurity-hosts.yml
- group: build
  href: https://artifacts.apis.io/sweetsecurity/integrations/sweetsecurity-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sweetsecurity-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sweetsecurity/vendors/sweetsecurity-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sweetsecurity-vendors.yml
- group: build
  href: https://artifacts.apis.io/sweetsecurity/packages/sweetsecurity-packages.yml
  title: ''
  type: SDKs
  url: packages/sweetsecurity-packages.yml
- group: build
  href: https://artifacts.apis.io/sweetsecurity/packages/sweetsecurity-packages.yml
  title: ''
  type: Packages
  url: packages/sweetsecurity-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.sweet.security/
- group: auth
  href: https://artifacts.apis.io/sweetsecurity/security/sweetsecurity-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sweetsecurity-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sweetsecurity/security/sweetsecurity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sweetsecurity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sweet.security/
- group: company
  title: ''
  type: Blog
  url: https://www.sweet.security/blog
- group: operate
  title: ''
  type: Contact
  url: https://www.sweet.security/contact
- group: build
  title: ''
  type: Integrations
  url: https://www.sweet.security/integrations
- group: start
  title: ''
  type: Login
  url: https://app.sweet.security/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sweet.security/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sweet.security/legal/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sweet-security/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Sweet_cloud_sec
coverage:
  checked: '2026-12-24'
  detail: Sweet announces an MCP server (blog, 2026-11-05) that requires signing in with a Sweet customer account, but publishes no API reference, OpenAPI/AsyncAPI/GraphQL contract, endpoint URL or tool list; the observed hi.sweet.security/mcp answers 403 and apidocs.sweet.security redirects to the homepage.
  evidence:
  - status: 200
    url: https://www.sweet.security/blog/sweet-makes-cloud-and-ai-security-easier-with-sweet-mcp-server
  - status: 403
    url: https://hi.sweet.security/mcp
  - status: 302
    url: https://apidocs.sweet.security/
  reason: auth-required
  state: gated
created: '2026-12-22'
description: Sweet Security is a runtime cloud and AI security company whose platform provides proactive runtime enforcement for cloud and AI workloads. Its runtime CNAPP and AI security platform covers cloud detection and response, runtime CSPM, vulnerability management, identity security, API security, AI agent and application security, AI guardrails, shadow AI discovery and AI governance for live production environments.
image: https://cdn.prod.website-files.com/671e67b935e33231695d5a63/6a58840bac551519698a9719_sweet-Autonomous%20Protection%20for%20the%20AI%20Enterprise.png
layout: provider
modified: '2026-12-24'
name: Sweet Security
nav: Providers
network: true
overview: 'Sweet Security is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud Security, AI Security, CNAPP, and Runtime Security.


  Sweet Security''s developer surface includes authentication, documentation, engineering blog, and 15 more developer resources.'
plans:
- name: Sweet Security Plans Pricing
  plan_count: 0
  slug: sweetsecurity-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Sweet Security Rate Limits
  slug: sweetsecurity-rate-limits
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 18.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.42
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sweet Security Authentication
  slug: sweetsecurity-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sweet Security Domain Security
  slug: sweetsecurity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sweet Security Trust Center
  slug: sweetsecurity-trust-center
  summary_line: trust center published
slug: sweetsecurity
tags:
- Company
- Cloud Security
- AI Security
- CNAPP
- Runtime Security
- Detection and Response
- API Security
website: https://www.sweet.security/
---
