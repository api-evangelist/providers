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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: JBPS Capital provides the Tideline platform for systematic market model signals.
  name: Tideline API
  slug: tideline
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/jbpscapital-com/security/jbpscapital-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/jbpscapital-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/jbpscapital-com/llms/jbpscapital-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jbpscapital-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/jbpscapital-com/well-known/jbpscapital-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jbpscapital-com-security.txt
- group: agent
  href: https://artifacts.apis.io/jbpscapital-com/well-known/jbpscapital-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jbpscapital-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jbpscapital-com/hosts/jbpscapital-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jbpscapital-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jbpscapital-com/vendors/jbpscapital-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jbpscapital-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/jbpscapital-com/security/jbpscapital-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jbpscapital-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jbpscapital-com/security/jbpscapital-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jbpscapital-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jbpscapital.com/
- group: docs
  title: ''
  type: APIReference
  url: https://tideline.jbpscapital.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://tideline.jbpscapital.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tideline.jbpscapital.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tideline.jbpscapital.com/privacy
coverage:
  checked: '2026-11-13'
  detail: Tideline documentation provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract files.
  evidence:
  - status: 0
    url: https://api.jbpscapital.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: JBPS Capital LLC is a Florida-based research and technology company that builds systematic, rules‑based market models and publishes their signals through its Tideline platform. The firm focuses on disciplined engineering, machine‑assisted hypothesis research, and impersonal publications, providing subscribers with model states without offering personalized investment advice. It operates from Miami, FL, and emphasizes transparency, risk disclosure, and open methodology.
image: https://jbpscapital.com/og-image.png
layout: provider
modified: '2026-11-12'
name: JBPS Capital LLC
nav: Providers
network: true
overview: 'JBPS Capital LLC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Research, Technology, Systematic, and Market Models.


  JBPS Capital LLC''s developer surface includes API reference, getting-started guide, and 11 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 15.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.53
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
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
screenshot: https://apis.io/screenshots/jbpscapital-com/jbpscapital-com-2026-12-08T221640.png
security:
- kind: domain-security
  name: JBPS Capital LLC Domain Security
  slug: jbpscapital-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: JBPS Capital LLC Vulnerability Disclosure
  slug: jbpscapital-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jbpscapital-com
tags:
- Finance
- Research
- Technology
- Systematic
- Market Models
website: https://jbpscapital.com/
---
