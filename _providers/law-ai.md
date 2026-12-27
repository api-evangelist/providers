---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    auth_clarity: false
    cli: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Law.AI MCP Server provides tools for searching lawyers, retrieving profiles, practice areas, and jurisdictions via the MCP protocol.
  name: Law.AI MCP Server
  slug: law-ai-mcp
artifact_total: 7
common:
- group: auth
  title: ''
  type: Compliance
  url: https://law.ai/security
- group: agent
  href: https://artifacts.apis.io/law-ai/llms/law-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/law-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/law-ai/hosts/law-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/law-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/law-ai/vendors/law-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/law-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://law.ai/security
- group: auth
  href: https://artifacts.apis.io/law-ai/security/law-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/law-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/law-ai/security/law-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/law-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://law.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://law.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://law.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://law.ai/api
- group: start
  title: ''
  type: GettingStarted
  url: https://law.ai/developers
- group: operate
  title: ''
  type: Support
  url: https://support.law.ai/support/home
- group: company
  title: ''
  type: Blog
  url: https://law.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://law.ai/lawyers/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://law.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://law.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/law-ai/terms/law-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/law-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/law-ai/privacy/law-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/law-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/law-ai/compliance/law-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/law-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/law-ai/eligibility/law-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/law-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/law-ai/data-license/law-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/law-ai-data-license.yml
created: '2026-10-30'
description: Law.AI is an AI-powered lawyer directory and matching platform that helps users find trusted, bar-verified attorneys across the United States. With over 838,000 verified lawyer profiles, the service lets users search by practice area, city, and state, and provides AI-driven matching to connect clients with the most suitable legal professionals. The platform is free to use and aims to expand access to justice.
image: https://law.ai/brand-v2/social-banner-1500x500.png
layout: provider
mcp_servers:
- description: Law.AI MCP Server — Verified lawyer and attorney search, discovery, and matching for AI
  name: law-ai MCP Server
  slug: law-ai
modified: '2026-10-30'
name: law-ai
nav: Providers
network: true
overview: 'law-ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Artificial Intelligence, Law, Directory, and Marketplace.


  law-ai''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: law-ai Plans Pricing
  plan_count: 0
  slug: law-ai-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: law-ai Rate Limits
  slug: law-ai-rate-limits
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 28.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.3
  coverage:
    artifact_dirs: 29
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.3
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/law-ai/law-ai-2026-11-03T134719.png
security:
- kind: authentication
  name: law-ai Authentication
  slug: law-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: law-ai Domain Security
  slug: law-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: law-ai Trust Center
  slug: law-ai-trust-center
  summary_line: SOC 2, GDPR
slug: law-ai
tags:
- Legal Tech
- Artificial Intelligence
- Law
- Directory
- Marketplace
website: https://law.ai/
---
