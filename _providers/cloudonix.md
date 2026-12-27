---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for managing customers, domains, subscribers, applications, and calls.
  name: Cloudonix Voice API
  slug: cloudonix-voice-api
- baseURL: https://api.cloudonix.io
  baseurl_source: declared
  description: 'Cloudonix V1 API: 0 operations.'
  name: Cloudonix V1 API
  slug: cloudonix-v1-api
artifact_total: 7
asyncapis:
- description: ''
  name: Cloudonix Webhooks
  slug: cloudonix-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/cloudonix/rate-limits/cloudonix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudonix-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudonix/plans/cloudonix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudonix-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cloudonix/vocabulary/cloudonix-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cloudonix-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cloudonix/asyncapi/cloudonix-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cloudonix-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/cloudonix/authentication/cloudonix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudonix-authentication.yml
- group: design
  href: https://artifacts.apis.io/cloudonix/conformance/cloudonix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudonix-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cloudonix/llms/cloudonix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudonix-llms.txt
- group: auth
  href: https://artifacts.apis.io/cloudonix/well-known/cloudonix-api-cloudonix-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cloudonix-api-cloudonix-io-security.txt
- group: agent
  href: https://artifacts.apis.io/cloudonix/well-known/cloudonix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudonix-well-known.yml
- group: other
  href: https://artifacts.apis.io/cloudonix/hosts/cloudonix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudonix-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloudonix/vendors/cloudonix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloudonix-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudonix
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.cloudonix.com/Documentation/quick-start
- group: auth
  href: https://artifacts.apis.io/cloudonix/security/cloudonix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudonix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cloudonix.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.cloudonix.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.cloudonix.com/Documentation/Introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developers.cloudonix.com/cloudonixRestOpenAPI
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cloudonix.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.cloudonix.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cloudonix.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cloudonix.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://tickets.cloudonix.io
created: '2026-11-29'
description: Cloudonix is an AI‑first telephony orchestration platform that connects voice agents with any telephony system. It provides a robust voice API, call‑flow builder, programmable transfers, and AI‑driven voice applications. The platform enables businesses to build voice AI experiences, automate sales, support, and customer interactions, and offers flexible SIP trunking, agentic voice trunking, and elastic scaling. Cloudonix serves enterprises seeking to integrate voice AI into their communications stack, offering documentation, SDKs, and a developer portal for rapid integration.
image: https://cloudonix.com/og/home.png
layout: provider
modified: '2026-11-29'
name: Cloudonix
nav: Providers
network: true
overview: 'Cloudonix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including V1 API, and 1 more. Tagged areas include Company, Telephony, Artificial Intelligence, Voice, and Platform.


  The Cloudonix catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Cloudonix''s developer surface includes authentication, getting-started guide, documentation, API reference, pricing, engineering blog, support, and 16 more developer resources.'
plans:
- name: Cloudonix Plans Pricing
  plan_count: 5
  slug: cloudonix-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Cloudonix Rate Limits
  slug: cloudonix-rate-limits
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 44.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.9
  coverage:
    artifact_dirs: 18
    catalog_earned: 58.3
    catalog_earned_first_party: 20.0
    catalog_gap: 56.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 8.3
    contract_quality: 41.8
    developer_ergonomics: 46.5
    discoverability: 83.9
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.9
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Cloudonix Authentication
  slug: cloudonix-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cloudonix Domain Security
  slug: cloudonix-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: cloudonix
tags:
- Company
- Telephony
- Artificial Intelligence
- Voice
- Platform
website: https://www.cloudonix.com
---
