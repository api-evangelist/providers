---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (registry name com.controldrill/mcp, Streamable HTTP) to list, schedule, and retrieve evidence for ControlDrill incident-response tabletop exercises. Authenticatio
  name: ControlDrill MCP Server
  slug: controldrill-mcp-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/controldrill-com/plans/controldrill-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/controldrill-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/controldrill-com/security/controldrill-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/controldrill-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/controldrill-com/authentication/controldrill-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/controldrill-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/controldrill-com/llms/controldrill-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/controldrill-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/controldrill-com/well-known/controldrill-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/controldrill-com-security.txt
- group: agent
  href: https://artifacts.apis.io/controldrill-com/well-known/controldrill-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/controldrill-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/controldrill-com/hosts/controldrill-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/controldrill-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/controldrill-com/vendors/controldrill-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/controldrill-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/controldrill
- group: company
  title: ''
  type: Website
  url: https://controldrill.com/
- group: company
  title: ''
  type: Blog
  url: https://controldrill.com/blog
- group: operate
  title: ''
  type: FAQ
  url: https://controldrill.com/faq
- group: start
  title: ''
  type: SignUp
  url: https://session.controldrill.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://app.stackwitness.com/s/controldrill
- group: commercial
  title: ''
  type: TermsOfService
  url: https://controldrill.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://controldrill.com/privacy
- group: auth
  href: https://artifacts.apis.io/controldrill-com/security/controldrill-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/controldrill-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/controldrill-com/security/controldrill-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/controldrill-com-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/controldrill-com/terms/controldrill-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/controldrill-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/controldrill-com/privacy/controldrill-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/controldrill-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/controldrill-com/eligibility/controldrill-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/controldrill-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/controldrill-com/ai-preferences/controldrill-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/controldrill-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/controldrill-com/data-license/controldrill-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/controldrill-com-data-license.yml
created: '2026-11-04'
description: ControlDrill runs facilitated incident response tabletop exercises tailored to a customer's own systems and IR plan, recording every decision with attribution and timestamps and producing an evidence packet for auditors (e.g. SOC 2 and ISO 27001 annual incident response plan tests). It sells exercises at a flat price via a self-serve checkout and publishes a remote MCP server (com.controldrill/mcp) for listing, scheduling and retrieving evidence for exercises.
image: https://controldrill.com/og.png
layout: provider
modified: '2026-11-04'
name: ControlDrill
nav: Providers
network: true
overview: 'ControlDrill is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Incident Response, Tabletop Exercises, Compliance, and Security.


  ControlDrill''s developer surface includes authentication, engineering blog, FAQ, signup flow, and 19 more developer resources.'
plans:
- name: ControlDrill Plans Pricing
  plan_count: 1
  slug: controldrill-com-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: ControlDrill Rate Limits
  slug: controldrill-com-rate-limits
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 15.1
      score: 25.2
      weight: 0.15
    base: 28.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.31
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 85.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ControlDrill Authentication
  slug: controldrill-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ControlDrill Domain Security
  slug: controldrill-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: ControlDrill Vulnerability Disclosure
  slug: controldrill-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: controldrill-com
tags:
- Company
- Incident Response
- Tabletop Exercises
- Compliance
- Security
- SOC 2
- Audit Evidence
- MCP
website: https://controldrill.com/
---
