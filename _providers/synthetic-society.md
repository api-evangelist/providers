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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: operate
  title: ''
  type: ChangeLog
  url: https://syntheticsociety.ai/changelog
- group: other
  href: https://artifacts.apis.io/synthetic-society/hosts/synthetic-society-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/synthetic-society-hosts.yml
- group: auth
  href: https://artifacts.apis.io/synthetic-society/security/synthetic-society-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synthetic-society-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://syntheticsociety.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://syntheticsociety.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://syntheticsociety.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://syntheticsociety.ai/contact
coverage:
  checked: '2026-12-24'
  detail: syntheticsociety.ai is a Framer placeholder that renders only the company name and an 'Apply to Join' mailto link; its sitemap lists a privacy policy, a book-a-call contact page and unedited template changelog posts for a product called OrbAI, with no docs, API host or contract (api., docs. and app.syntheticsociety.ai do not resolve), and the 'syntheticsociety' GitHub org belongs to an unrelated Oxford Internet Institute lab.
  evidence:
  - status: 200
    url: https://syntheticsociety.ai/
  - status: 200
    url: https://syntheticsociety.ai/sitemap.xml
  - status: 200
    url: https://syntheticsociety.ai/contact
  - status: 200
    url: https://syntheticsociety.ai/changelog
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Synthetic Society is a New York City startup in Y Combinator's Summer 2025 batch. Its website describes it as building synthetic users to automate end-to-end QA and UX testing, enabling rapid bug detection and better user experiences, while its Y Combinator listing describes it as synthetic videos to power marketing. The company publishes no public API, developer documentation, SDKs or machine-readable contracts; its site offers an Apply to Join email link and a book-a-call contact page.
image: https://framerusercontent.com/images/L5d2ISVpnzdgtUhBamzd6LPpI.png
layout: provider
modified: '2026-12-24'
name: Synthetic Society
nav: Providers
network: true
overview: 'Synthetic Society is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Synthetic Users, QA Testing, and UX Testing.


  Synthetic Society''s developer surface includes changelog, support, and 5 more developer resources.'
plans:
- name: Synthetic Society Plans Pricing
  plan_count: 0
  slug: synthetic-society-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Synthetic Society Rate Limits
  slug: synthetic-society-rate-limits
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 9.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.24
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Synthetic Society Domain Security
  slug: synthetic-society-domain-security
  summary_line: TLSv1.3 · HSTS
slug: synthetic-society
tags:
- Company
- Artificial Intelligence
- Synthetic Users
- QA Testing
- UX Testing
- Y Combinator
website: https://syntheticsociety.ai/
---
