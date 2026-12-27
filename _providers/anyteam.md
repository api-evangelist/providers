---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/anyteam/plans/anyteam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anyteam-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/anyteam/changelog/anyteam-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/anyteam-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://anyteam.com/security/
- group: design
  href: https://artifacts.apis.io/anyteam/lifecycle/anyteam-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/anyteam-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/anyteam/conformance/anyteam-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anyteam-conformance.yml
- group: agent
  href: https://artifacts.apis.io/anyteam/llms/anyteam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anyteam-llms.txt
- group: other
  href: https://artifacts.apis.io/anyteam/hosts/anyteam-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anyteam-hosts.yml
- group: build
  href: https://artifacts.apis.io/anyteam/integrations/anyteam-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/anyteam-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/anyteam/packages/anyteam-packages.yml
  title: ''
  type: SDKs
  url: packages/anyteam-packages.yml
- group: build
  href: https://artifacts.apis.io/anyteam/packages/anyteam-packages.yml
  title: ''
  type: Packages
  url: packages/anyteam-packages.yml
- group: company
  title: ''
  type: Website
  url: https://anyteam.com/
- group: auth
  href: https://artifacts.apis.io/anyteam/security/anyteam-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/anyteam-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/anyteam/security/anyteam-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anyteam-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/anyteam/security/anyteam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anyteam-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://anyteam.com/library/guides/
- group: company
  title: ''
  type: Blog
  url: https://anyteam.com/blog-and-guides/
- group: commercial
  title: ''
  type: Pricing
  url: https://anyteam.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://anyteam.com/contact/
- group: start
  title: ''
  type: Login
  url: https://app-v3.anyteam.com/
- group: company
  title: ''
  type: Newsroom
  url: https://anyteam.com/press/
- group: auth
  title: ''
  type: Security
  url: https://anyteam.com/security/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anyteam.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anyteam.com/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/anyteamai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/anyteamai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCINuYkoTgojo6LtVqWfu6Xg
created: '2026-12-09'
description: AnyTeam is an agentic revenue orchestration platform for B2B sales organizations, co-founded by Ajay Arora and Jeff Yoshimura. Its revenue agents learn how a team wins and work from a shared memory of the team's deals, keeping CRM data up to date, supporting pipeline reviews, forecasting, win-loss analysis and sales enablement for sales reps, sales leaders, post-sales teams, RevOps and GTM engineering. The company states SOC 2 Type II and ISO/IEC 27001 compliance and is backed by SignalFire.
image: https://anyteam.com/og-image.jpg
layout: provider
modified: '2026-12-09'
name: AnyTeam
nav: Providers
network: true
overview: 'AnyTeam is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Revenue Operations, AI Agents, and CRM.


  AnyTeam''s developer surface includes changelog, documentation, engineering blog, pricing, support, YouTube channel, and 20 more developer resources.'
plans:
- name: AnyTeam Plans Pricing
  plan_count: 4
  slug: anyteam-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: AnyTeam Rate Limits
  slug: anyteam-rate-limits
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    base: 30.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.07
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AnyTeam Domain Security
  slug: anyteam-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AnyTeam Vulnerability Disclosure
  slug: anyteam-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: AnyTeam Trust Center
  slug: anyteam-trust-center
  summary_line: SOC 2, ISO 27001
slug: anyteam
tags:
- Company
- Sales
- Revenue Operations
- AI Agents
- CRM
- Sales Enablement
- Forecasting
website: https://anyteam.com/
---
