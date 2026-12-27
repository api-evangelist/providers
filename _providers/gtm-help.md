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
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/gtm-help/plans/gtm-help-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gtm-help-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gtm-help/changelog/gtm-help-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gtm-help-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://gtm.help/security
- group: design
  href: https://artifacts.apis.io/gtm-help/conformance/gtm-help-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gtm-help-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gtm-help/llms/gtm-help-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gtm-help-llms.txt
- group: auth
  href: https://artifacts.apis.io/gtm-help/well-known/gtm-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gtm-help-security.txt
- group: agent
  href: https://artifacts.apis.io/gtm-help/well-known/gtm-help-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gtm-help-well-known.yml
- group: other
  href: https://artifacts.apis.io/gtm-help/hosts/gtm-help-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gtm-help-hosts.yml
- group: other
  href: https://artifacts.apis.io/gtm-help/vendors/gtm-help-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gtm-help-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://gtm.help/help
- group: auth
  title: ''
  type: Security
  url: https://gtm.help/security
- group: company
  title: ''
  type: Newsroom
  url: https://gtm.help/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://gtm.help/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://gtm.help/playbooks/saas-onboarding-activation-plan
- group: auth
  href: https://artifacts.apis.io/gtm-help/security/gtm-help-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gtm-help-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gtm-help/security/gtm-help-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gtm-help-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gtm-help/security/gtm-help-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gtm-help-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gtm.help/
- group: commercial
  title: ''
  type: Pricing
  url: https://gtm.help/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gtm.help/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gtm.help/privacy
coverage:
  checked: '2026-11-11'
  detail: Documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 404
    url: https://gtm.help/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: gtm.help is an AI‑powered growth marketing platform that monitors your market daily, discovers where potential buyers are discussing your niche, and delivers ranked, personalized growth plays with ready‑to‑ship drafts. Users can start with a 7‑day free trial to see actionable recommendations, automate outreach, and accelerate revenue growth for startups and SaaS businesses.
image: https://gtm.help/og/og-home.jpg?v=20261011
layout: provider
modified: '2026-11-10'
name: gtm.help
nav: Providers
network: true
overview: 'gtm.help is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Growth, Software-as-a-Service, and Startups.


  gtm.help''s developer surface includes changelog, support, getting-started guide, pricing, and 17 more developer resources.'
plans:
- name: gtm.help Plans Pricing
  plan_count: 1
  slug: gtm-help-plans-pricing
random_paper: 38
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    base: 26.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.31
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gtm-help/gtm-help-2026-12-08T213510.png
security:
- kind: domain-security
  name: gtm.help Domain Security
  slug: gtm-help-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: gtm.help Vulnerability Disclosure
  slug: gtm-help-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: gtm.help Trust Center
  slug: gtm-help-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
slug: gtm-help
tags:
- Artificial Intelligence
- Marketing
- Growth
- Software-as-a-Service
- Startups
website: https://gtm.help/
---
