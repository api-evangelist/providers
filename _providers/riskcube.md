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
- description: 'The RiskCube Partner API lets approved partners integrate RiskCube''s startup insurance quoting into their own products. Its documentation portal requires an emailed verification code sent only to the '
  name: RiskCube Partner API
  slug: riskcube-partner-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/riskcube/llms/riskcube-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/riskcube-llms.txt
- group: other
  href: https://artifacts.apis.io/riskcube/hosts/riskcube-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/riskcube-hosts.yml
- group: other
  href: https://artifacts.apis.io/riskcube/vendors/riskcube-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/riskcube-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://riskcube.com/
- group: auth
  href: https://artifacts.apis.io/riskcube/security/riskcube-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riskcube-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.riskcube.com/
- group: start
  title: ''
  type: Login
  url: https://app.riskcube.com/
- group: company
  title: ''
  type: Blog
  url: https://riskcube.com/resources/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://riskcube.com/press/
- group: operate
  title: ''
  type: Support
  url: https://riskcube.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://riskcube.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://riskcube.com/terms/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/riskcube/
- group: other
  title: ''
  type: X
  url: https://x.com/RiskCube_ai
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://riskcube.com/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://riskcube.com/privacy/
coverage:
  checked: '2026-12-23'
  detail: The RiskCube Partner API docs at docs.riskcube.com render only an email one-time-code gate stating "Only active Riskcube partners can access this page", and the Insurance API menu item on riskcube.com links to the /contact/ sales form.
  evidence:
  - status: 200
    url: https://docs.riskcube.com/
  - status: 200
    url: https://riskcube.com/contact/
  reason: partner-login
  state: gated
created: '2026-12-23'
description: RiskCube (RiskCube, Inc., with its licensed producer RiskCube Insurance Services, LLC) is a San Francisco insurance brokerage for startups, backed by Y Combinator. It compares carriers and places cyber, D&O, tech E&O, general liability, EPLI, AI and other commercial coverages, issuing Certificates of Insurance quickly through an online platform. It offers an Insurance API that lets partners embed insurance quoting in their own products, documented in a Partner API portal restricted to active RiskCube partners.
image: https://riskcube.com/riskcube-og.png
layout: provider
modified: '2026-12-23'
name: RiskCube
nav: Providers
network: true
overview: 'RiskCube is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Business Insurance, and Startups.


  RiskCube''s developer surface includes documentation, engineering blog, support, and 13 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.35
      facet: regulatory
      mean: 16.6
      score: 14.3
      weight: 0.15
    base: 16.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.96
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RiskCube Domain Security
  slug: riskcube-domain-security
  summary_line: TLSv1.3 · DMARC
slug: riskcube
tags:
- Company
- Insurance
- Insurtech
- Business Insurance
- Startups
- Insurance Brokerage
- Cyber Insurance
- Embedded Insurance
website: https://riskcube.com/
---
