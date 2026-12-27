---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for OleaDesk platform, documented at the Guides page.
  name: OleaDesk API
  slug: oleadesk-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/oleadesk-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/oleadesk-com/plans/oleadesk-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oleadesk-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oleadesk-com/changelog/oleadesk-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/oleadesk-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://oleadesk.com/trust
- group: auth
  title: ''
  type: Security
  url: https://oleadesk.com/legal
- group: agent
  href: https://artifacts.apis.io/oleadesk-com/llms/oleadesk-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oleadesk-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/oleadesk-com/well-known/oleadesk-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oleadesk-com-security.txt
- group: agent
  href: https://artifacts.apis.io/oleadesk-com/well-known/oleadesk-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oleadesk-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/oleadesk-com/hosts/oleadesk-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oleadesk-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/oleadesk-com/vendors/oleadesk-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oleadesk-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oleadesk.com/terms
- group: operate
  title: ''
  type: Support
  url: https://oleadesk.com/help
- group: operate
  title: ''
  type: StatusPage
  url: https://oleadesk.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oleadesk.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://oleadesk.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.oleadesk.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://oleadesk.com/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://oleadesk.com/changelog
- group: auth
  href: https://artifacts.apis.io/oleadesk-com/security/oleadesk-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/oleadesk-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/oleadesk-com/security/oleadesk-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oleadesk-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oleadesk-com/security/oleadesk-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oleadesk-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oleadesk.com/
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC spec found on any discovered host.
  evidence:
  - status: timeout
    url: https://api.oleadesk.com/openapi.json
  - status: 404
    url: https://app.oleadesk.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: OleaDesk is a desktop‑based export outreach platform that helps food and beverage producers find qualified buyers worldwide. Built by Clearpath Goods, LLC, it combines AI‑generated personalized email drafts with user‑approved sending, ensuring data stays on the user’s machine. The service offers free trials, tiered pricing, and integrates with users’ own email clients to automate market expansion without compromising privacy.
image: https://oleadesk.com/opengraph-image?fe71a36e9d72fbbb
layout: provider
modified: '2026-11-19'
name: OleaDesk
nav: Providers
network: true
overview: 'OleaDesk is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Export, Artificial Intelligence, Email Automation, B2B, and Food Industry.


  OleaDesk''s developer surface includes changelog, support, pricing, documentation, and 18 more developer resources.'
plans:
- name: OleaDesk Plans Pricing
  plan_count: 4
  slug: oleadesk-com-plans-pricing
random_paper: 4
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 31.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.45
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.4
  provenance:
    mcp: unknown
    skills: unknown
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
  name: OleaDesk Domain Security
  slug: oleadesk-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OleaDesk Vulnerability Disclosure
  slug: oleadesk-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: OleaDesk Trust Center
  slug: oleadesk-com-trust-center
  summary_line: SOC 2, ISO 27001
slug: oleadesk-com
tags:
- Export
- Artificial Intelligence
- Email Automation
- B2B
- Food Industry
website: https://oleadesk.com/
---
