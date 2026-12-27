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
- description: API for Labs Companies' AI platforms
  name: Labs API
  slug: labs-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/labs/hosts/labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/labs-hosts.yml
- group: auth
  href: https://artifacts.apis.io/labs/security/labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/labs/security/labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://labscompanies.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LabsCompanies
- group: company
  title: ''
  type: Newsroom
  url: https://labscompanies.ai/newsroom
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://labscompanies.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://labscompanies.ai/terms
coverage:
  checked: '2026-12-05'
  detail: OpenAPI spec endpoints returned 404 HTML pages, no machine‑readable contract was found.
  evidence:
  - status: 404
    url: https://labscompanies.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Labs Companies, Inc. is a frontier intelligence and human‑enhancement technology supercompany that builds AI‑driven platforms to heighten cognition, perception, and interaction. Their mission is to accelerate embodied existence, inspire creativity, and expand human potential through innovative products such as LabsAI, LabsIntelligence, and Vococa‑1 voice models.
image: https://labscompanies.ai/assets/og/labs-logo.jpg?v=20260904b
layout: provider
modified: '2026-12-05'
name: Labs Companies
nav: Providers
network: true
overview: Labs Companies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Human-Enhancement, Technology, and Innovation.
random_paper: 18
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 11.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.93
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
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/labs/labs-2026-12-08T223809.png
security:
- kind: domain-security
  name: Labs Companies Domain Security
  slug: labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Labs Companies Vulnerability Disclosure
  slug: labs-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: labs
tags:
- Company
- Artificial Intelligence
- Human-Enhancement
- Technology
- Innovation
website: https://labscompanies.ai
---
