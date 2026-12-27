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
- description: Ethos provides an API-driven platform for enterprise data integration and workflow automation. Documentation is not publicly machine‑readable; attempts to fetch OpenAPI specifications return 404 or re
  name: Ethos API
  slug: ethos-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/askethos-com/well-known/askethos-com-begun-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/askethos-com-begun-security.txt
- group: auth
  href: https://artifacts.apis.io/askethos-com/security/askethos-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/askethos-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/askethos-com/well-known/askethos-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/askethos-com-security.txt
- group: agent
  href: https://artifacts.apis.io/askethos-com/well-known/askethos-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/askethos-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/askethos-com/hosts/askethos-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/askethos-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://begun.com:443/terms
- group: operate
  title: ''
  type: Support
  url: https://begun.com:443/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://begun.com:443/privacy
- group: company
  title: ''
  type: Blog
  url: https://begun.com:443/blog
- group: auth
  href: https://artifacts.apis.io/askethos-com/security/askethos-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/askethos-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/askethos-com/security/askethos-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/askethos-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.askethos.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://www.askethos.com/api/mcp
  - status: 401
    url: https://begun.com/api/mcp
  - status: 200
    url: https://www.askethos.com/
  reason: partner-login
  state: gated
created: '2026-12-09'
description: Ethos is a technology company focused on providing API-driven solutions for enterprise data integration and workflow automation. The company offers a platform that enables developers to connect disparate services, orchestrate processes, and expose unified APIs for internal and external consumption. Ethos emphasizes security, scalability, and developer-friendly tooling, aiming to simplify complex integration challenges for businesses across various industries.
image: https://begun.com/begun-share.png
layout: provider
modified: '2026-12-09'
name: Ethos
nav: Providers
network: true
overview: 'Ethos is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Training, Market Research, Expert Network, and Talent recruiting.


  Ethos'' developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 11.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.6
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.9
    operational_transparency: 9.5
  previous_composite: 12.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ethos Domain Security
  slug: askethos-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Ethos Vulnerability Disclosure
  slug: askethos-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: askethos-com
tags:
- AI Training
- Market Research
- Expert Network
- Talent recruiting
website: https://www.askethos.com/
---
