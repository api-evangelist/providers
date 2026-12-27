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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Kyber provides AI-powered claims communications automation for P&C carriers. Documentation is at https://www.askkyber.com/.
  name: Kyber API
  slug: kyber-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/kyber/hosts/kyber-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kyber-hosts.yml
- group: other
  href: https://artifacts.apis.io/kyber/vendors/kyber-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kyber-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.askkyber.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.askkyber.com/news
- group: auth
  href: https://artifacts.apis.io/kyber/security/kyber-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kyber-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kyber/security/kyber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kyber-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://askkyber.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://askkyber.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://askkyber.com/terms-of-service
- group: operate
  title: ''
  type: Contact
  url: https://askkyber.com/contact
- group: company
  title: ''
  type: Blog
  url: https://askkyber.com/news
created: '2026-12-20'
description: Kyber provides an AI‑powered platform that drafts, reviews, and sends claims communications for property and casualty (P&C) insurance carriers. The solution automates policy‑detail extraction, compliance checks, and omnichannel delivery, allowing adjusters and claims teams to focus on resolution. It integrates with existing workflows and systems such as Guidewire.
image: https://cdn.prod.website-files.com/6601bdaf5b18c8471b39f1de/6606e46a18d2113ad66de7e8_OG%20Image.jpg
layout: provider
modified: '2026-12-20'
name: Kyber
nav: Providers
network: true
overview: 'Kyber is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Insurance, Claims, and Automation.


  Kyber''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.41
      facet: regulatory
      mean: 16.6
      score: 13.9
      weight: 0.15
    base: 12.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.48
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kyber Domain Security
  slug: kyber-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Kyber Trust Center
  slug: kyber-trust-center
  summary_line: trust center published
slug: kyber
tags:
- Company
- Artificial Intelligence
- Insurance
- Claims
- Automation
- Property and Casualty
website: https://askkyber.com
---
