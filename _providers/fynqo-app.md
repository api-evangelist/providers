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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public read-only endpoints for Cracks Index dataset and schema.org JSON-LD.
  name: Fynqo Public API
  slug: fynqo-public-api
- baseURL: https://api.fynqo.app
  baseurl_source: declared
  description: Public read-only endpoints. The Cracks Index dataset is CC-BY-4.0. The knowledge-graph endpoints serve schema.org JSON-LD.
  name: Fynqo Public API .well-known API
  slug: fynqo-public-api-well-known-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/fynqo-app/rules/fynqo-app-rules.yml
  title: ''
  type: Spectral
  url: rules/fynqo-app-rules.yml
- group: design
  href: https://artifacts.apis.io/fynqo-app/conformance/fynqo-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fynqo-app-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://fynqo.app/legal/security
- group: design
  href: https://artifacts.apis.io/fynqo-app/errors/fynqo-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fynqo-app-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/fynqo-app/well-known/fynqo-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fynqo-app-security.txt
- group: agent
  href: https://artifacts.apis.io/fynqo-app/well-known/fynqo-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fynqo-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/fynqo-app/hosts/fynqo-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fynqo-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/fynqo-app/vendors/fynqo-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fynqo-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fynqo.app/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://fynqo.app/help
- group: operate
  title: ''
  type: StatusPage
  url: https://fynqo.app/status
- group: auth
  title: ''
  type: Security
  url: https://fynqo.app/legal/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fynqo.app/privacy
- group: start
  title: ''
  type: Login
  url: https://fynqo.app/login
- group: auth
  href: https://artifacts.apis.io/fynqo-app/security/fynqo-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fynqo-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fynqo-app/security/fynqo-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fynqo-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fynqo-app/security/fynqo-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fynqo-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fynqo.app/
- group: company
  title: ''
  type: Blog
  url: https://fynqo.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://fynqo.app/prijzen
created: '2026-11-09'
description: Fynqo brings together finances, documents and tasks for individuals, client work, and organizations. It offers an overview platform to manage money matters, paperwork, and workflows, providing tools to start and streamline financial and document processes.
image: https://fynqo.app/og/default.png
layout: provider
modified: '2026-11-09'
name: Fynqo
nav: Providers
network: true
overview: 'Fynqo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Public API .well-known API, and 1 more. Tagged areas include Finance, Document Management, Task Management, Software-as-a-Service, and Productivity.


  The Fynqo catalog on APIs.io includes 1 Spectral governance ruleset.


  Fynqo''s developer surface includes support, engineering blog, pricing, and 17 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Fynqo API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: fynqo-app-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    base: 33.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.2
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 38.0
    developer_ergonomics: 7.0
    discoverability: 76.8
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.2
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/fynqo-app/fynqo-app-2026-12-08T211155.png
security:
- kind: domain-security
  name: Fynqo Domain Security
  slug: fynqo-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Fynqo Vulnerability Disclosure
  slug: fynqo-app-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Fynqo Trust Center
  slug: fynqo-app-trust-center
  summary_line: SOC 2, ISO 27001
slug: fynqo-app
tags:
- Finance
- Document Management
- Task Management
- Software-as-a-Service
- Productivity
- Company
website: https://fynqo.app/
---
