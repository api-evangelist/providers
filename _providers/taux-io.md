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
- description: TauX provides AI-driven financial analytics platform.
  name: taux-io
  slug: taux-io
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/taux-io/security/taux-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/taux-io-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/taux-io/llms/taux-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taux-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/taux-io/well-known/taux-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/taux-io-security.txt
- group: agent
  href: https://artifacts.apis.io/taux-io/well-known/taux-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taux-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/taux-io/hosts/taux-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taux-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/taux-io/vendors/taux-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taux-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taux.io/en-US/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taux.io/en-US/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/taux-io
- group: auth
  href: https://artifacts.apis.io/taux-io/security/taux-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/taux-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/taux-io/security/taux-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taux-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taux.io/
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on discovered hosts.
  evidence:
  - status: 0
    url: https://api.taux.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: TauX (拓思科技股份有限公司) is a Taiwan‑based technology company that helps small and medium businesses adopt and integrate AI solutions. It offers AI implementation, digital advertising, SEO/GEO, Google Workspace integration, AI education, AI adversarial testing, and Google SecOps services. Headquartered in Kaohsiung, it serves enterprises across Taiwan, turning AI from a showcase into a usable system.
image: https://taux.io/static/og/zh-Hant-TW.png
layout: provider
modified: '2026-11-25'
name: TauX
nav: Providers
network: true
overview: TauX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Adoption, Marketing, Training, Security, and Consulting.
random_paper: 31
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    base: 9.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.6
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TauX Domain Security
  slug: taux-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: TauX Vulnerability Disclosure
  slug: taux-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: taux-io
tags:
- AI Adoption
- Marketing
- Training
- Security
- Consulting
website: https://taux.io/
---
