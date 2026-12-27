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
- group: company
  title: ''
  type: Website
  url: https://www.quintoandar.com.br
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.quintoandar.com.br/ajuda
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quintoandar.com.br/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quintoandar.com.br/politica-de-privacidade
- group: agent
  href: https://artifacts.apis.io/quinto-andar/well-known/quinto-andar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quinto-andar-well-known.yml
- group: auth
  href: https://artifacts.apis.io/quinto-andar/well-known/quinto-andar-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/quinto-andar-security.txt
- group: auth
  href: https://artifacts.apis.io/quinto-andar/security/quinto-andar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quinto-andar-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/quinto-andar/security/quinto-andar-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/quinto-andar-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://bugcrowd.com/engagements/quintoandar
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quintoandar
- group: commercial
  href: https://artifacts.apis.io/quinto-andar/terms/quinto-andar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/quinto-andar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/quinto-andar/privacy/quinto-andar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/quinto-andar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/quinto-andar/eligibility/quinto-andar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/quinto-andar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/quinto-andar/ai-preferences/quinto-andar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/quinto-andar-ai-preferences.yml
created: '2026-07-17'
description: QuintoAndar is a Brazilian proptech real-estate marketplace that lets people rent and buy homes online without a guarantor, with digital visit scheduling, digital contract signing, rent and sale pricing intelligence (QPreço), owner financial management, and a real-estate consortium financing program. It operates a two-sided marketplace across major Brazilian cities including São Paulo, Rio de Janeiro, Belo Horizonte, Porto Alegre, Campinas, and Curitiba, earning revenue on rental and sales commissions. Surfaced as a portfolio company of ribbit-capital and enriched into the API Evangelist network. No public developer API surface was found; the company does publish a security.txt with a Bugcrowd bug bounty program.
image: https://www.quintoandar.com.br/favicon.ico
layout: provider
modified: '2026-08-08'
name: Quinto Andar
nav: Providers
network: true
overview: Quinto Andar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, PropTech, Real Estate, Marketplace, and Rentals.
random_paper: 35
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 13.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.42
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/quinto-andar/quinto-andar-2026-09-02T152701.png
security:
- kind: domain-security
  name: Quinto Andar Domain Security
  slug: quinto-andar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Quinto Andar Vulnerability Disclosure
  slug: quinto-andar-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: quinto-andar
tags:
- Company
- PropTech
- Real Estate
- Marketplace
- Rentals
- Brazil
- Housing
website: https://www.quintoandar.com.br
---
