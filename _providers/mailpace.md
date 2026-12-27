---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: MailPace Agentic Access
  operation_count: 11
  slug: mailpace-agentic-access
  summary_line: 11 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Delivers outbound, Ed25519-signed event callbacks (email.queued, email.delivered, email.deferred, email.bounced, email.spam) to your endpoints. Configured per domain in the MailPace dashboard; the pub
  name: MailPace Webhooks API
  slug: mailpace-webhooks-api
- baseURL: https://app.mailpace.com/api/v1
  baseurl_source: declared
  description: Manage per-domain API tokens.
  name: MailPace API Tokens API
  slug: mailpace-api-tokens-api
- baseURL: https://app.mailpace.com/api/v1
  baseurl_source: declared
  description: Manage sending domains and DKIM verification.
  name: MailPace Domains API
  slug: mailpace-domains-api
- baseURL: https://app.mailpace.com/api/v1
  baseurl_source: declared
  description: Send transactional email.
  name: MailPace Send API
  slug: mailpace-send-api
artifact_total: 15
collections:
- collection_type: open
  name: MailPace API Tokens API
  slug: open-mailpace-api-tokens-api
- collection_type: open
  name: MailPace API Tokens Domains API
  slug: open-mailpace-domains-api
- collection_type: open
  name: MailPace API Tokens Send API
  slug: open-mailpace-send-api
- collection_type: open
  name: MailPace API
  slug: open-mailpace
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://mailpace.com/rss.xml
- group: agent
  href: https://artifacts.apis.io/mailpace/agentic-access/mailpace-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mailpace-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mailpace/security/mailpace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailpace-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mailpace/authentication/mailpace-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailpace-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mailpace
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mailpace
- group: company
  title: ''
  type: Website
  url: https://mailpace.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mailpace.com
- group: commercial
  href: https://artifacts.apis.io/mailpace/plans/mailpace-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailpace-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mailpace/rate-limits/mailpace-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mailpace-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mailpace/finops/mailpace-finops.yml
  title: ''
  type: FinOps
  url: finops/mailpace-finops.yml
created: '2026-06-20'
description: MailPace is a fast, privacy-focused transactional email API for developers. It delivers application email - password resets, receipts, notifications - over a simple HTTPS REST API and SMTP, with DKIM-verified sending domains, Ed25519-signed webhooks, and EU-based hosting.
finops:
- has_sources: true
  method: generated
  name: MailPace Finops
  primary_unit: ''
  service_category: Email and Messaging
  slug: mailpace-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mailpace.png
layout: provider
modified: '2026-10-06'
name: MailPace
nav: Providers
network: true
overview: 'MailPace publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including API Tokens API, Domains API, Send API, and 1 more. Tagged areas include Email, Transactional Email, Messaging, SMTP, and Privacy.


  The MailPace catalog on APIs.io includes 1 Spectral governance ruleset.


  MailPace''s developer surface includes authentication, documentation, and 9 more developer resources.'
plans:
- name: MailPace Plans Pricing
  plan_count: 2
  slug: mailpace-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: MailPace Rate Limits
  slug: mailpace-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: MailPace API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: mailpace-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.29
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 54.8
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 28.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mailpace/mailpace-2026-06-20T184903.png
security:
- kind: authentication
  name: MailPace Authentication
  slug: mailpace-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: MailPace Domain Security
  slug: mailpace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mailpace
tags:
- Email
- Transactional Email
- Messaging
- SMTP
- Privacy
website: https://mailpace.com
---
