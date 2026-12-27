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
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: DevReply provides a native in‑app chat solution that lets users message developers directly from iOS, Android, or web apps.
  name: DevReply API
  slug: devreply-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/devreply-com/llms/devreply-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/devreply-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/devreply-com/well-known/devreply-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/devreply-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/devreply-com/hosts/devreply-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/devreply-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/devreply-com/vendors/devreply-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/devreply-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/devreply-com/security/devreply-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/devreply-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://devreply.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://devreply.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://devreply.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://devreply.com/privacy.html
- group: operate
  title: ''
  type: Support
  url: https://devreply.com/support-chat-swiftui.html
- group: commercial
  href: https://artifacts.apis.io/devreply-com/terms/devreply-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/devreply-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/devreply-com/privacy/devreply-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/devreply-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/devreply-com/eligibility/devreply-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/devreply-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/devreply-com/ai-preferences/devreply-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/devreply-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/devreply-com/data-license/devreply-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/devreply-com-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: MCP endpoint https://api.devreply.com/mcp returns 401 Unauthorized, indicating the API is behind authentication.
  evidence:
  - status: 401
    url: https://api.devreply.com/mcp
  reason: auth-required
  state: gated
created: '2026-10-30'
description: DevReply provides a native in‑app chat solution that lets users message developers directly from iOS, Android, or web apps. Messages are delivered to a developer inbox with device and version metadata, enabling rapid response to user feedback and preventing negative reviews. The service is free for manual handling and offers a paid agent‑assist tier. The company’s API enables integration of the chat widget into applications via a simple JavaScript snippet or native SDKs, and the MCP endpoint https://api.devreply.com/mcp allows tool integration. DevReply aims to improve developer‑user communication and app reputation.
image: https://devreply.com/assets/og.png?v=3
layout: provider
modified: '2026-10-30'
name: devreply-com
nav: Providers
network: true
overview: 'devreply-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Chat, Customer Service, Mobile, and Web.


  devreply-com''s developer surface includes pricing, support, and 13 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.47
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/devreply-com/devreply-com-2026-11-03T130614.png
security:
- kind: domain-security
  name: devreply-com Domain Security
  slug: devreply-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: devreply-com
tags:
- Company
- Chat
- Customer Service
- Mobile
- Web
- Developer Tools
website: https://devreply.com/
---
