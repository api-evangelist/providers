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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.infor.com/
- group: agent
  href: https://artifacts.apis.io/infor-deutschland/llms/infor-deutschland-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infor-deutschland-llms.txt
- group: auth
  href: https://artifacts.apis.io/infor-deutschland/well-known/infor-deutschland-careers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/infor-deutschland-careers-security.txt
- group: agent
  href: https://artifacts.apis.io/infor-deutschland/well-known/infor-deutschland-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/infor-deutschland-well-known.yml
- group: other
  href: https://artifacts.apis.io/infor-deutschland/hosts/infor-deutschland-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infor-deutschland-hosts.yml
- group: other
  href: https://artifacts.apis.io/infor-deutschland/vendors/infor-deutschland-vendors.yml
  title: ''
  type: Vendors
  url: vendors/infor-deutschland-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://community.infor.com/entry/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.infor.com/about/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.infor.com/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.infor.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://community.infor.com/releases/
- group: start
  title: ''
  type: GettingStarted
  url: https://community.infor.com/categories/onboarding-hub
- group: auth
  href: https://artifacts.apis.io/infor-deutschland/security/infor-deutschland-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/infor-deutschland-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/infor-deutschland/security/infor-deutschland-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infor-deutschland-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.infor.com/de-de
- group: docs
  title: ''
  type: Documentation
  url: https://www.infor.com/de-de/resources
- group: company
  title: ''
  type: Blog
  url: https://www.infor.com/de-de/blog
- group: company
  title: ''
  type: Careers
  url: https://www.infor.com/de-de/about/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.infor.com/de-de/about/contact
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://careers.infor.com/mcp
  - status: 403
    url: https://www.infor.com/mcp
  - status: 200
    url: https://www.infor.com/de-de
  reason: partner-login
  state: gated
created: '2026-11-29'
description: Infor (Deutschland) provides enterprise software and cloud ERP solutions tailored for the German market, offering industry‑specific applications, AI‑enhanced workflows, and cloud‑based platforms that help businesses streamline operations, improve agility, and leverage data-driven insights across manufacturing, distribution, and services sectors.
image: https://dam.infor.com/api/public/content/fca0303b32134113a26a902dbc37cc37?v=c3920804
layout: provider
modified: '2026-11-29'
name: Infor (Deutschland)
nav: Providers
network: true
overview: 'Infor (Deutschland) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise Software, Cloud ERP, AI-enhanced, and German Market.


  Infor (Deutschland)''s developer surface includes signup flow, changelog, getting-started guide, documentation, engineering blog, and 14 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 15.1
      score: 25.0
      weight: 0.15
    base: 22.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.27
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Infor (Deutschland) Domain Security
  slug: infor-deutschland-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Infor (Deutschland) Trust Center
  slug: infor-deutschland-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, FedRAMP, GDPR
slug: infor-deutschland
tags:
- Company
- Enterprise Software
- Cloud ERP
- AI-enhanced
- German Market
website: https://www.infor.com/de-de
---
