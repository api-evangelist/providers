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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/finalpeace-co/plans/finalpeace-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finalpeace-co-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://finalpeace.co/security
- group: agent
  href: https://artifacts.apis.io/finalpeace-co/llms/finalpeace-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finalpeace-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/finalpeace-co/well-known/finalpeace-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finalpeace-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/finalpeace-co/hosts/finalpeace-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finalpeace-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/finalpeace-co/vendors/finalpeace-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finalpeace-co-vendors.yml
- group: auth
  href: https://artifacts.apis.io/finalpeace-co/security/finalpeace-co-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/finalpeace-co-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/finalpeace-co/security/finalpeace-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finalpeace-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finalpeace.co/
- group: company
  title: ''
  type: Blog
  url: https://finalpeace.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://finalpeace.co/pricing
- group: auth
  title: ''
  type: Security
  url: https://finalpeace.co/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finalpeace.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finalpeace.co/terms
- group: start
  title: ''
  type: SignUp
  url: https://app.finalpeace.co/auth/signup
- group: start
  title: ''
  type: Login
  url: https://app.finalpeace.co/auth/signin
- group: company
  title: ''
  type: About
  url: https://finalpeace.co/about
- group: operate
  title: ''
  type: Contact
  url: https://finalpeace.co/contact
- group: company
  title: ''
  type: Partnerships
  url: https://finalpeace.co/partnerships
coverage:
  checked: '2026-11-07'
  detail: FinalPeace is a consumer end-of-life planning web app (sign in / sign up at app.finalpeace.co); the marketing site has no developers, docs or API section, api/docs/developers subdomains do not resolve, and no OpenAPI/GraphQL/MCP/AsyncAPI contract is served on any owned host.
  evidence:
  - status: 200
    url: https://finalpeace.co/
  - status: 0
    url: https://api.finalpeace.co/
  - status: 0
    url: https://docs.finalpeace.co/
  - status: 0
    url: https://developers.finalpeace.co/
  - status: 403
    url: https://finalpeace.co/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-07'
description: FinalPeace is an end-of-life and legacy planning service made by Final Peace, Inc., a small company in Los Angeles founded by Adam and Mark Blazer. It helps individuals and families write a last will and testament, a power of attorney and a health care directive from plain-English answers written to their state's signing requirements, guided by an AI assistant called Grace. Finalized documents, insurance policies, account details, funeral wishes and letters to loved ones are kept in an encrypted PeaceVault that a named person can request read-only access to after a death. Membership is $49 a year and includes a printed set mailed to US addresses. FinalPeace is not a law firm and does not give legal advice.
layout: provider
modified: '2026-11-07'
name: FinalPeace
nav: Providers
network: true
overview: 'FinalPeace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legacy Planning, Estate Planning, Last Will and Testament, Power of Attorney, and Health Care Directive.


  FinalPeace''s developer surface includes engineering blog, pricing, signup flow, and 16 more developer resources.'
plans:
- name: FinalPeace Plans Pricing
  plan_count: 2
  slug: finalpeace-co-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.1
      facet: regulatory
      mean: 13.2
      score: 20.5
      weight: 0.15
    base: 20.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.17
  coverage:
    artifact_dirs: 10
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 9.5
  previous_composite: 21.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FinalPeace Domain Security
  slug: finalpeace-co-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: FinalPeace Trust Center
  slug: finalpeace-co-trust-center
  summary_line: SOC 2, ISO 27001
slug: finalpeace-co
tags:
- Legacy Planning
- Estate Planning
- Last Will and Testament
- Power of Attorney
- Health Care Directive
- Advance Directive
- Document Vault
- Legal Documents
- End-of-Life Planning
- Consumer
website: https://finalpeace.co/
---
