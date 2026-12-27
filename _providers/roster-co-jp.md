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
    auth_clarity: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
asyncapis:
- description: ''
  name: Roster Co Jp Webhooks
  slug: roster-co-jp-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/roster-co-jp/plans/roster-co-jp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roster-co-jp-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/roster-co-jp/asyncapi/roster-co-jp-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/roster-co-jp-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/roster-co-jp/security/roster-co-jp-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/roster-co-jp-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/roster-co-jp/llms/roster-co-jp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roster-co-jp-llms.txt
- group: auth
  href: https://artifacts.apis.io/roster-co-jp/well-known/roster-co-jp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/roster-co-jp-security.txt
- group: agent
  href: https://artifacts.apis.io/roster-co-jp/well-known/roster-co-jp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roster-co-jp-well-known.yml
- group: other
  href: https://artifacts.apis.io/roster-co-jp/hosts/roster-co-jp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roster-co-jp-hosts.yml
- group: other
  href: https://artifacts.apis.io/roster-co-jp/vendors/roster-co-jp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roster-co-jp-vendors.yml
- group: auth
  href: https://artifacts.apis.io/roster-co-jp/security/roster-co-jp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/roster-co-jp-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/roster-co-jp/security/roster-co-jp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roster-co-jp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roster.co.jp/
- group: docs
  title: ''
  type: Documentation
  url: https://roster.co.jp/help
- group: start
  title: ''
  type: GettingStarted
  url: https://roster.co.jp/start
- group: operate
  title: ''
  type: Support
  url: https://roster.co.jp/help/contact
- group: company
  title: ''
  type: Blog
  url: https://roster.co.jp/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://roster.co.jp/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roster.co.jp/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roster.co.jp/privacy
- group: start
  title: ''
  type: SignUp
  url: https://roster.co.jp/signup
coverage:
  checked: '2026-11-23'
  detail: API documentation page renders via JavaScript and provides no machine‑readable spec.
  evidence:
  - status: 200
    url: https://roster.co.jp/help/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: ROSTER is a Japanese AI-powered recruitment platform that automates candidate and job data entry, matching, and communication. It integrates with various job boards, media, and company hiring pages, using AI to parse and organize information, streamline workflows, and provide analytics. The service offers tiered pricing, free trials, and supports agencies, staffing firms, and corporate recruiters, emphasizing data security and compliance with Japanese regulations.
image: https://roster.co.jp/opengraph-image-pwu6ef?edc027454e7e9924
layout: provider
modified: '2026-11-23'
name: ROSTER
nav: Providers
network: true
overview: 'ROSTER is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Recruiting, Artificial Intelligence, Human Resources, Japan, and Software-as-a-Service.


  The ROSTER catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  ROSTER''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, signup flow, and 13 more developer resources.'
plans:
- name: ROSTER Plans Pricing
  plan_count: 6
  slug: roster-co-jp-plans-pricing
random_paper: 29
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 18.8
      score: 21.4
      weight: 0.15
    base: 36.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.84
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 36.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ROSTER Domain Security
  slug: roster-co-jp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ROSTER Vulnerability Disclosure
  slug: roster-co-jp-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: roster-co-jp
tags:
- Recruiting
- Artificial Intelligence
- Human Resources
- Japan
- Software-as-a-Service
website: https://roster.co.jp/
---
