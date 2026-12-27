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
api_count: 1
apis:
- description: RadMail provides an AI‑powered email operating system with endpoints for email triage and drafting. Documentation is at the guides page.
  name: RadMail API
  slug: radmail-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://radmail.ai/trust
- group: agent
  href: https://artifacts.apis.io/radmail-ai/llms/radmail-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/radmail-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/radmail-ai/well-known/radmail-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/radmail-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/radmail-ai/well-known/radmail-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/radmail-ai-app-security.txt
- group: agent
  href: https://artifacts.apis.io/radmail-ai/well-known/radmail-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/radmail-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/radmail-ai/hosts/radmail-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/radmail-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/radmail-ai/vendors/radmail-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/radmail-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.radmail.ai/trust
- group: docs
  title: ''
  type: Documentation
  url: https://radmail.ai/guides
- group: auth
  href: https://artifacts.apis.io/radmail-ai/security/radmail-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/radmail-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/radmail-ai/security/radmail-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/radmail-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://radmail.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://radmail.ai/try
- group: start
  title: ''
  type: SignUp
  url: https://app.radmail.ai/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://radmail.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://radmail.ai/terms
coverage:
  checked: '2026-11-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.radmail.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: RadMail is an AI‑powered email operating system that triages inbound messages, surfaces the most important ones, and drafts follow‑up replies. Built by the RadMail team, a Sureel venture, it targets regulated industries such as finance, healthcare, and government, offering a human‑only safeguard against business‑email compromise. The platform is in pre‑release, with a free sign‑up and an MCP sandbox for AI agents.
image: https://radmail.ai/opengraph-image?8f09a41eadf64905
layout: provider
modified: '2026-11-22'
name: RadMail
nav: Providers
network: true
overview: 'RadMail is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Email, Productivity, Security, and Regulated Industries.


  RadMail''s developer surface includes documentation, pricing, signup flow, and 13 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 17.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.32
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RadMail Domain Security
  slug: radmail-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RadMail Vulnerability Disclosure
  slug: radmail-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: radmail-ai
tags:
- Artificial Intelligence
- Email
- Productivity
- Security
- Regulated Industries
website: https://radmail.ai/
---
