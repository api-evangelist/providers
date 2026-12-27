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
    cli: quarter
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
  score: 18.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/privadovpn-com/plans/privadovpn-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/privadovpn-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/privadovpn-com/cli/privadovpn-com-cli.yml
  title: ''
  type: CLI
  url: cli/privadovpn-com-cli.yml
- group: agent
  href: https://artifacts.apis.io/privadovpn-com/llms/privadovpn-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/privadovpn-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/privadovpn-com/well-known/privadovpn-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/privadovpn-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/privadovpn-com/hosts/privadovpn-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/privadovpn-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/privadovpn-com/vendors/privadovpn-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/privadovpn-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://privadovpn.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://support.privadovpn.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.privadovpn.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privadovpn.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://privadovpn.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://privadovpn.com/company/media/
- group: start
  title: ''
  type: Login
  url: https://app.privadovpn.com/sign-in
- group: company
  title: ''
  type: Blog
  url: https://blog.privadovpn.com
- group: start
  title: ''
  type: GettingStarted
  url: https://support.privadovpn.com/kb/article/840-2wire-router-setup-for-smart-dns-proxy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/privadovpn
- group: auth
  href: https://artifacts.apis.io/privadovpn-com/security/privadovpn-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/privadovpn-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://privadovpn.com/
- group: commercial
  href: https://artifacts.apis.io/privadovpn-com/terms/privadovpn-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/privadovpn-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/privadovpn-com/privacy/privadovpn-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/privadovpn-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/privadovpn-com/eligibility/privadovpn-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/privadovpn-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/privadovpn-com/ai-preferences/privadovpn-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/privadovpn-com-ai-preferences.yml
coverage:
  checked: '2026-10-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://privadovpn.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-25'
description: PrivadoVPN offers a comprehensive online security suite combining high‑speed VPN services with antivirus, ad‑blocking, parental controls, smart DNS, and email relay. Built on AES‑256 encryption and a strict no‑log policy, it provides unlimited device connections, SOCKS5 proxy, kill‑switch, and multi‑platform apps for Windows, macOS, Android, iOS, and popular browsers. The service targets privacy‑focused consumers and businesses seeking robust protection against tracking, malware, and data leaks.
layout: provider
modified: '2026-10-25'
name: Privado
nav: Providers
network: true
overview: 'Privado is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include VPN, Security, Privacy, Antivirus, and Ad Blocking.


  Privado''s developer surface includes CLI, support, pricing, engineering blog, getting-started guide, and 17 more developer resources.'
plans:
- name: Privado Plans Pricing
  plan_count: 3
  slug: privadovpn-com-plans-pricing
random_paper: 21
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 28.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.49
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 53.6
    operational_transparency: 19.0
  previous_composite: 28.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/privadovpn-com/privadovpn-com-2026-11-03T141457.png
security:
- kind: domain-security
  name: Privado Domain Security
  slug: privadovpn-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: privadovpn-com
tags:
- VPN
- Security
- Privacy
- Antivirus
- Ad Blocking
website: https://privadovpn.com/
---
