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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/mailopoly-com/well-known/mailopoly-com-mailopoly-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mailopoly-com-mailopoly-security.txt
- group: commercial
  href: https://artifacts.apis.io/mailopoly-com/plans/mailopoly-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailopoly-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mailopoly-com/llms/mailopoly-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailopoly-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/mailopoly-com/well-known/mailopoly-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mailopoly-com-www-security.txt
- group: auth
  href: https://artifacts.apis.io/mailopoly-com/well-known/mailopoly-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mailopoly-com-security.txt
- group: agent
  href: https://artifacts.apis.io/mailopoly-com/well-known/mailopoly-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailopoly-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailopoly-com/hosts/mailopoly-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailopoly-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mailopoly.com/terms/
- group: auth
  title: ''
  type: Security
  url: https://www.mailopoly.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mailopoly.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mailopoly.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.mailopoly.com/news/
- group: auth
  href: https://artifacts.apis.io/mailopoly-com/security/mailopoly-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mailopoly-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mailopoly-com/security/mailopoly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailopoly-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailopoly.com/
coverage:
  checked: '2026-11-17'
  detail: No OpenAPI or other machine‑readable contract was found at https://api.mailopoly.com/openapi.json (404).
  evidence:
  - status: 404
    url: https://api.mailopoly.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Mailopoly is an AI‑powered email assistant that unifies Gmail, Outlook, Yahoo and any IMAP mailbox into a single smart inbox. It automatically filters noise, extracts invoices, drafts replies in your voice, and offers a built‑in AI life assistant called Poly. Based in Sydney, Australia, Mailopoly provides a personal assistant for your inbox, helping you manage tasks, clean your inbox and interact with apps via AI.
layout: provider
modified: '2026-11-17'
name: Mailopoly Pty Limited
nav: Providers
network: true
overview: 'Mailopoly Pty Limited is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Application, AI Agents, Unified Inbox, and Business.


  Mailopoly Pty Limited''s developer surface includes pricing and 14 more developer resources.'
plans:
- name: Mailopoly Pty Limited Plans Pricing
  plan_count: 5
  slug: mailopoly-com-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 17.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.73
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 19.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mailopoly-com/mailopoly-com-2026-12-08T225808.png
security:
- kind: domain-security
  name: Mailopoly Pty Limited Domain Security
  slug: mailopoly-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mailopoly Pty Limited Vulnerability Disclosure
  slug: mailopoly-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mailopoly-com
tags:
- Email
- Application
- AI Agents
- Unified Inbox
- Business
website: https://mailopoly.com/
---
