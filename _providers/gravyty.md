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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AI‑powered engagement platform for higher education and nonprofit institutions
  name: Gravyty API
  slug: gravyty-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: agent
  href: https://artifacts.apis.io/gravyty/llms/gravyty-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gravyty-llms.txt
- group: other
  href: https://artifacts.apis.io/gravyty/hosts/gravyty-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gravyty-hosts.yml
- group: other
  href: https://artifacts.apis.io/gravyty/vendors/gravyty-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gravyty-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.gravyty.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gravyty.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trust.gravyty.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://gravyty.com/resources/news/
- group: start
  title: ''
  type: Login
  url: https://app.gravyty.com/saml/login
- group: docs
  title: ''
  type: Documentation
  url: https://gravyty.com/resources/guides/
- group: auth
  href: https://artifacts.apis.io/gravyty/security/gravyty-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gravyty-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gravyty/security/gravyty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gravyty-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gravyty.com
- group: company
  title: ''
  type: Website
  url: https://gravyty.com
coverage:
  checked: '2026-12-03'
  detail: The public website renders content via JavaScript, preventing machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://gravyty.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Gravyty provides an AI‑powered engagement platform for higher education and nonprofit institutions, enabling personalized real‑time interactions with students, alumni, and donors. The solution helps institutions increase enrollment, improve retention, and boost fundraising by delivering chat, voice, and messaging assistants that answer questions instantly, automate outreach, and streamline community building across campuses.
image: https://gravyty.com/wp-content/uploads/2025/07/hero_cutout-1-1.png
layout: provider
modified: '2026-12-02'
name: Gravyty
nav: Providers
network: true
overview: 'Gravyty is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Higher Education, Alumni Engagement, Fundraising, and Software-as-a-Service.


  Gravyty''s developer surface includes documentation and 13 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 18.4
      score: 21.2
      weight: 0.15
    base: 16.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.08
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 17.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gravyty/gravyty-2026-12-08T213150.png
security:
- kind: domain-security
  name: Gravyty Domain Security
  slug: gravyty-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Gravyty Vulnerability Disclosure
  slug: gravyty-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gravyty
tags:
- Artificial Intelligence
- Higher Education
- Alumni Engagement
- Fundraising
- Software-as-a-Service
website: https://gravyty.com
---
