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
- description: API for Verificate AI platform providing evidence-backed AI services. Documentation at /docs.
  name: Verificate API
  slug: verificate-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://verificate.ai/security/
- group: design
  href: https://artifacts.apis.io/verificate-ai/conformance/verificate-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verificate-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/verificate-ai/llms/verificate-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verificate-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/verificate-ai/well-known/verificate-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/verificate-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/verificate-ai/well-known/verificate-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verificate-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/verificate-ai/hosts/verificate-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/verificate-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/verificate-ai/vendors/verificate-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/verificate-ai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://verificate.ai/news
- group: start
  title: ''
  type: Login
  url: https://verificate.ai/auth/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Verificate-Dev
- group: auth
  href: https://artifacts.apis.io/verificate-ai/security/verificate-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/verificate-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/verificate-ai/security/verificate-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/verificate-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/verificate-ai/security/verificate-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verificate-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verificate.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://verificate.ai/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://verificate.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://verificate.ai/terms
- group: operate
  title: ''
  type: Contact
  url: https://verificate.ai/contact
- group: auth
  title: ''
  type: Security
  url: https://verificate.ai/security
created: '2026-11-27'
description: Verificate provides evidence-backed AI solutions that enable repeatable, governed decisions for enterprises. Founded in 2025 in Sydney, Australia, the company offers Verificate Gate for AI software quality, an Inference Engine with confidence scoring, and Hybrid Intelligence for cited knowledge. Their platform emphasizes data control, on‑premise deployment, and integration with existing infrastructure, targeting organizations that need trustworthy AI outcomes.
image: https://verificate.ai/logos/Verificate%20Green%20Background.png
layout: provider
modified: '2026-11-27'
name: Verificate
nav: Providers
network: true
overview: 'Verificate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Enterprise, Governance, Evidence, and Australia.


  Verificate''s developer surface includes documentation and 18 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    base: 21.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.75
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 76.8
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Verificate Domain Security
  slug: verificate-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Verificate Vulnerability Disclosure
  slug: verificate-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Verificate Trust Center
  slug: verificate-ai-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: verificate-ai
tags:
- Artificial Intelligence
- Enterprise
- Governance
- Evidence
- Australia
website: https://verificate.ai/
---
