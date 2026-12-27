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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Portal for families to manage babysitting services.
  name: Family Portal
  slug: family-portal
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/babacerta-com-br/llms/babacerta-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/babacerta-com-br-llms.txt
- group: other
  href: https://artifacts.apis.io/babacerta-com-br/hosts/babacerta-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/babacerta-com-br-hosts.yml
- group: auth
  href: https://artifacts.apis.io/babacerta-com-br/security/babacerta-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/babacerta-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://babacerta.com.br/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://babacerta.com.br/portal-da-familia/
- group: start
  title: ''
  type: GettingStarted
  url: https://babacerta.com.br/como-funciona/
- group: operate
  title: ''
  type: Support
  url: https://babacerta.com.br/suporte/
- group: company
  title: ''
  type: Blog
  url: https://babacerta.com.br/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://babacerta.com.br/termos-de-uso/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://babacerta.com.br/politica-privacidade/
- group: commercial
  href: https://artifacts.apis.io/babacerta-com-br/terms/babacerta-com-br-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/babacerta-com-br-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/babacerta-com-br/privacy/babacerta-com-br-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/babacerta-com-br-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/babacerta-com-br/eligibility/babacerta-com-br-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/babacerta-com-br-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/babacerta-com-br/ai-preferences/babacerta-com-br-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/babacerta-com-br-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/babacerta-com-br/data-license/babacerta-com-br-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/babacerta-com-br-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: Babá Certa provides a family portal but does not expose a public API.
  evidence:
  - status: 200
    url: https://babacerta.com.br/
  reason: not-a-software-company
  state: none
created: '2026-11-02'
description: 'A Babá Certa é o app brasileiro de babás verificadas: identidade dos dois lados, CPF na Receita Federal e antecedentes consultados por nossa conta, moderação ativa e antifraude. Vaga grátis, babá nunca paga.'
image: https://babacerta.com.br/logo-120.png
layout: provider
modified: '2026-11-02'
name: Babá Certa
nav: Providers
network: true
overview: 'Babá Certa is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Babysitting, Marketplace, Verification, Brazil, and Childcare.


  Babá Certa''s developer surface includes getting-started guide, support, engineering blog, and 12 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 18.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.57
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/babacerta-com-br/babacerta-com-br-2026-12-08T193646.png
security:
- kind: domain-security
  name: Babá Certa Domain Security
  slug: babacerta-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: babacerta-com-br
tags:
- Babysitting
- Marketplace
- Verification
- Brazil
- Childcare
website: https://babacerta.com.br/
---
