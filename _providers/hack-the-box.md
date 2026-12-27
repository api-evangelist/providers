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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Hack The Box platform offering labs, challenges, and enterprise cyber range services. Documentation is available on the public website but no machine‑readable contract is published.
  name: Hack The Box API
  slug: hack-the-box-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/hack-the-box/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.hackthebox.eu/
- group: auth
  href: https://artifacts.apis.io/hack-the-box/security/hack-the-box-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/hack-the-box-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/hack-the-box/llms/hack-the-box-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hack-the-box-llms.txt
- group: auth
  href: https://artifacts.apis.io/hack-the-box/well-known/hack-the-box-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hack-the-box-security.txt
- group: auth
  href: https://artifacts.apis.io/hack-the-box/well-known/hack-the-box-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hack-the-box-help-security.txt
- group: auth
  href: https://artifacts.apis.io/hack-the-box/well-known/hack-the-box-hackthebox-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hack-the-box-hackthebox-security.txt
- group: auth
  href: https://artifacts.apis.io/hack-the-box/well-known/hack-the-box-enterprise-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hack-the-box-enterprise-help-security.txt
- group: agent
  href: https://artifacts.apis.io/hack-the-box/well-known/hack-the-box-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hack-the-box-well-known.yml
- group: other
  href: https://artifacts.apis.io/hack-the-box/hosts/hack-the-box-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hack-the-box-hosts.yml
- group: other
  href: https://artifacts.apis.io/hack-the-box/vendors/hack-the-box-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hack-the-box-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.hackthebox.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hackthebox.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hackthebox.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.hackthebox.com/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hackthebox
- group: company
  title: ''
  type: Blog
  url: https://www.hackthebox.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://academy.hackthebox.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.hackthebox.com/
- group: auth
  href: https://artifacts.apis.io/hack-the-box/security/hack-the-box-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hack-the-box-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hack-the-box/security/hack-the-box-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hack-the-box-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hack-the-box/security/hack-the-box-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hack-the-box-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hackthebox.com
coverage:
  checked: '2026-12-03'
  detail: The provider's public documentation pages describe the API but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published.
  evidence:
  - status: 200
    url: https://www.hackthebox.com/get-started
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Hack The Box (HTB) is a cybersecurity training platform that offers hands‑on labs, capture‑the‑flag challenges, and enterprise‑grade cyber‑range services. It enables individuals and organizations to develop, assess, and certify security skills through realistic, gamified environments, supporting both offensive and defensive learning pathways.
image: https://www.hackthebox.com/hubfs/OG_hackthebox.com_1200x630.jpg
layout: provider
modified: '2026-12-03'
name: Hack the Box
nav: Providers
network: true
overview: 'Hack the Box is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cybersecurity, Training, Platform, Capture The Flag, and Enterprise.


  Hack the Box''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, and 18 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 22.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 76.8
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.3
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hack-the-box/hack-the-box-2026-12-08T213716.png
security:
- kind: domain-security
  name: Hack the Box Domain Security
  slug: hack-the-box-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Hack the Box Vulnerability Disclosure
  slug: hack-the-box-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Hack the Box Trust Center
  slug: hack-the-box-trust-center
  summary_line: SOC 2, ISO 27001
slug: hack-the-box
tags:
- Cybersecurity
- Training
- Platform
- Capture The Flag
- Enterprise
website: https://www.hackthebox.com
---
