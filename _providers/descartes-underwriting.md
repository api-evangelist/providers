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
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/descartes-underwriting/security/descartes-underwriting-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/descartes-underwriting-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://descartesunderwriting.com/
- group: company
  title: ''
  type: Blog
  url: https://descartesunderwriting.com/insights
- group: operate
  title: ''
  type: Support
  url: https://descartesunderwriting.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://descartesunderwriting.com/legal-information
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://descartesunderwriting.com/legal-information
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/descartes-underwriting
- group: agent
  href: https://artifacts.apis.io/descartes-underwriting/llms/descartes-underwriting-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/descartes-underwriting-llms.txt
- group: commercial
  href: https://artifacts.apis.io/descartes-underwriting/plans/descartes-underwriting-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/descartes-underwriting-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/descartes-underwriting/terms/descartes-underwriting-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/descartes-underwriting-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/descartes-underwriting/privacy/descartes-underwriting-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/descartes-underwriting-privacy-policy.yml
coverage:
  checked: '2026-08-17'
  detail: Descartes Underwriting distributes bespoke parametric cover through corporate brokers and ships no public developer surface at all — /api, /docs, /developers, /openapi.json and every /.well-known/ path on descartesunderwriting.com return HTTP 404, no api./developer./docs./portal./ broker./app. subdomain resolves in DNS, and the company's seven public GitHub repositories are hiring technical tests and internal training rather than client SDKs.
  evidence:
  - status: 404
    url: https://descartesunderwriting.com/developers
  - status: 404
    url: https://descartesunderwriting.com/openapi.json
  - status: 404
    url: https://descartesunderwriting.com/.well-known/agent-card.json
  - status: 0
    url: https://api.descartesunderwriting.com/
  - status: 200
    url: https://api.github.com/orgs/descartes-underwriting/repos
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Descartes Underwriting is a Paris-headquartered insurtech, founded in 2019, specializing in parametric insurance for climate, natural-catastrophe, cyber, and emerging corporate risks. It operates two complementary entities — Descartes Underwriting, a global parametric managing general agent (MGA), and Descartes Insurance, an ACPR-licensed European full-stack carrier — using AI, satellite imagery, IoT sensor data, and scientific risk models to structure index-based covers that pay out automatically within days when a predefined trigger is met, without a traditional claims-adjustment process. Backed by Battery Ventures and other investors, the company serves 600+ large corporations and public entities through corporate brokers across 20+ offices worldwide. No public developer API or documentation is published; the company distributes coverage through brokers rather than a self-serve API surface.
image: https://descartesunderwriting.com/themes/custom/webui/images/logo.svg
layout: provider
modified: '2026-08-17'
name: Descartes Underwriting
nav: Providers
network: true
overview: 'Descartes Underwriting is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Parametric Insurance, Insurtech, and Climate Risk.


  Descartes Underwriting''s developer surface includes engineering blog, support, and 9 more developer resources.'
plans:
- name: Descartes Underwriting Plans Pricing
  plan_count: 0
  slug: descartes-underwriting-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.89
      facet: regulatory
      mean: 16.6
      score: 10.7
      weight: 0.15
    base: 12.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.78
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/descartes-underwriting/descartes-underwriting-2026-07-25T211753.png
security:
- kind: domain-security
  name: Descartes Underwriting Domain Security
  slug: descartes-underwriting-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: descartes-underwriting
tags:
- Company
- Insurance
- Parametric Insurance
- Insurtech
- Climate Risk
- Reinsurance
- Risk Management
- Cyber Insurance
website: https://descartesunderwriting.com/
---
