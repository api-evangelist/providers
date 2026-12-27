---
access_model:
  confidence: low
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
    mcp_registry_listing: listed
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
  score: 6.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/ariadnemarketing-com/llms/ariadnemarketing-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ariadnemarketing-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ariadnemarketing-com/hosts/ariadnemarketing-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ariadnemarketing-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ariadnemarketing-com/vendors/ariadnemarketing-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ariadnemarketing-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ariadnemarketing-com/security/ariadnemarketing-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ariadnemarketing-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ariadnemarketing.com/
- group: company
  title: ''
  type: Blog
  url: https://ariadnemarketing.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ariadnemarketing.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ariadnemarketing.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://ariadnemarketing.com/login
- group: agent
  href: https://artifacts.apis.io/ariadnemarketing-com/mcp/ariadnemarketing-com-mcp.json
  title: ''
  type: MCPServer
  url: mcp/ariadnemarketing-com-mcp.json
- group: commercial
  href: https://artifacts.apis.io/ariadnemarketing-com/terms/ariadnemarketing-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ariadnemarketing-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ariadnemarketing-com/privacy/ariadnemarketing-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ariadnemarketing-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ariadnemarketing-com/eligibility/ariadnemarketing-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ariadnemarketing-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ariadnemarketing-com/ai-preferences/ariadnemarketing-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ariadnemarketing-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ariadnemarketing-com/data-license/ariadnemarketing-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ariadnemarketing-com-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://therapists.ariadnemarketing.com/mcp
  - status: 200
    url: https://ariadnemarketing.com/
  reason: no-developer-program
  state: none
created: '2026-11-01'
description: 'Ariadne writes a week of marketing for therapists in private practice: Google Business posts, social, referral emails, and a monthly blog, in your voice, with nothing posted without your approval. Small-business version available too. Weekly marketing content written in your voice. Built for therapists in private practice and small businesses.'
image: https://ariadnemarketing.com/og-image.png
layout: provider
mcp_servers:
- description: ''
  name: Ariadne MCP Server
  slug: ariadnemarketing-com-mcp-json
modified: '2026-11-01'
name: Ariadne
nav: Providers
network: true
overview: 'Ariadne is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, Therapists, Small Business, Automation, and Content.


  Ariadne''s developer surface includes engineering blog, signup flow, and 13 more developer resources.'
plans:
- name: Ariadne Plans Pricing
  plan_count: 0
  slug: ariadnemarketing-com-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Ariadne Rate Limits
  slug: ariadnemarketing-com-rate-limits
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.82
  coverage:
    artifact_dirs: 29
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
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.8
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ariadnemarketing-com/ariadnemarketing-com-2026-12-08T192820.png
security:
- kind: authentication
  name: Ariadne Authentication
  slug: ariadnemarketing-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Ariadne Domain Security
  slug: ariadnemarketing-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ariadnemarketing-com
tags:
- Marketing
- Therapists
- Small Business
- Automation
- Content
website: https://ariadnemarketing.com/
---
