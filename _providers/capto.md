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
- description: Capto provides a platform for startups to win federal contracts via AI agents and advisors.
  name: Capto API
  slug: capto-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://gocapto.com/support
- group: agent
  href: https://artifacts.apis.io/capto/llms/capto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/capto-llms.txt
- group: auth
  href: https://artifacts.apis.io/capto/well-known/capto-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/capto-security.txt
- group: agent
  href: https://artifacts.apis.io/capto/well-known/capto-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/capto-well-known.yml
- group: other
  href: https://artifacts.apis.io/capto/hosts/capto-hosts.yml
  title: ''
  type: Hosts
  url: hosts/capto-hosts.yml
- group: other
  href: https://artifacts.apis.io/capto/vendors/capto-vendors.yml
  title: ''
  type: Vendors
  url: vendors/capto-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gocapto.com/terms
- group: operate
  title: ''
  type: Support
  url: https://gocapto.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gocapto.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://gocapto.com/blog
- group: auth
  href: https://artifacts.apis.io/capto/security/capto-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/capto-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/capto/security/capto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gocapto.com/
coverage:
  checked: '2026-12-13'
  detail: Documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 404
    url: https://api.gocapto.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Capto helps startups win federal contracts with AI agents and advisors with government experience. It provides strategy, research, capture and proposal tools to accelerate federal revenue growth for emerging companies.
image: https://gocapto.com/opengraph-image?ce9147f0f2eda405
layout: provider
modified: '2026-12-13'
name: Capto
nav: Providers
network: true
overview: 'Capto is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, Artificial Intelligence, Startups, and Contracting.


  Capto''s developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 13.3
      score: 21.1
      weight: 0.15
    base: 13.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.71
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 14.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Capto Domain Security
  slug: capto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Capto Vulnerability Disclosure
  slug: capto-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: capto
tags:
- Company
- Government
- Artificial Intelligence
- Startups
- Contracting
website: https://gocapto.com/
---
