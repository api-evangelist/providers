---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ReplyPen provides an API for email drafting integration, but no public machine‑readable contract was found.
  name: ReplyPen API
  slug: replypen-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/replypen-com/plans/replypen-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/replypen-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://replypen.com/security
- group: agent
  href: https://artifacts.apis.io/replypen-com/llms/replypen-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/replypen-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/replypen-com/well-known/replypen-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/replypen-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/replypen-com/hosts/replypen-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/replypen-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/replypen-com/vendors/replypen-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/replypen-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://replypen.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://replypen.com/help
- group: auth
  title: ''
  type: Security
  url: https://replypen.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://replypen.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://replypen.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.replypen.com/signin/google?intent=signin&next=%2F
- group: company
  title: ''
  type: Blog
  url: https://replypen.com/blog
- group: auth
  href: https://artifacts.apis.io/replypen-com/security/replypen-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/replypen-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/replypen-com/security/replypen-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/replypen-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/replypen-com/security/replypen-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/replypen-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://replypen.com/
coverage:
  checked: '2026-11-23'
  detail: Public website and pricing page provide API description but no OpenAPI/AsyncAPI/GraphQL contract is available.
  evidence:
  - status: 200
    url: https://replypen.com/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: ReplyPen provides AI‑driven email drafting for customer support teams, automatically generating reply drafts in Gmail and Outlook based on a company’s own data, past communications, and website content. The service integrates as a Gmail add‑on and Outlook add‑in, offering B2B SaaS solutions for shared support inboxes, founder communications, and e‑commerce support, with a focus on improving response speed and consistency.
image: https://replypen.com/assets/og-image.png
layout: provider
modified: '2026-11-23'
name: ReplyPen
nav: Providers
network: true
overview: 'ReplyPen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Email, Customer Service, Software-as-a-Service, and Productivity.


  ReplyPen''s developer surface includes support, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: ReplyPen Plans Pricing
  plan_count: 1
  slug: replypen-com-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 22.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.32
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ReplyPen Domain Security
  slug: replypen-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: ReplyPen Vulnerability Disclosure
  slug: replypen-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: ReplyPen Trust Center
  slug: replypen-com-trust-center
  summary_line: SOC 2, GDPR
slug: replypen-com
tags:
- Artificial Intelligence
- Email
- Customer Service
- Software-as-a-Service
- Productivity
website: https://replypen.com/
---
