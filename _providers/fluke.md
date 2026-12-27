---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'API advertised on the fluke empresas virtual-lines product page: "compre, ative e cancele linhas pelo seu sistema, via API e webhook" (buy, activate and cancel lines from your own system via API and w'
  name: fluke empresas API
  slug: fluke-empresas-api
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/fluke/integrations/fluke-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/fluke-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/fluke/plans/fluke-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fluke-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/fluke/well-known/fluke-intercom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fluke-intercom-security.txt
- group: auth
  href: https://artifacts.apis.io/fluke/well-known/fluke-api-intercom-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fluke-api-intercom-help-security.txt
- group: agent
  href: https://artifacts.apis.io/fluke/well-known/fluke-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fluke-well-known.yml
- group: other
  href: https://artifacts.apis.io/fluke/hosts/fluke-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fluke-hosts.yml
- group: other
  href: https://artifacts.apis.io/fluke/vendors/fluke-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fluke-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fluke/security/fluke-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fluke-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flu.ke/
- group: operate
  title: ''
  type: Support
  url: https://intercom.help/sos-fluke-operadora/pt-BR
- group: operate
  title: ''
  type: FAQ
  url: https://flu.ke/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flu.ke/termos-de-uso
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flu.ke/politica-de-privacidade
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/flukeoperadora
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/fluke/
coverage:
  checked: '2026-12-16'
  detail: flu.ke/empresas/produtos/linhas-virtuais advertises buying, activating and cancelling lines "via API e webhook", but no API reference, OpenAPI or webhook spec is public and the only linked surface, empresa.flu.ke, redirects to /auth/sign-in.
  evidence:
  - status: 200
    url: https://flu.ke/empresas/produtos/linhas-virtuais
  - status: 200
    url: https://empresa.flu.ke/
  - status: 200
    url: https://flu.ke/empresas
  reason: customer-only-docs
  state: gated
created: '2026-12-16'
description: fluke (Fluke Operadora; legal entity FLUKE TELEFONIA MÓVEL CELULAR LTDA, CNPJ 31.904.610/0001-43, São Carlos, SP) is a Y Combinator-backed, fully digital mobile carrier (MVNO) in Brazil. It sells no-contract mobile plans with 5G data, unlimited calls and eSIM over the Vivo network, managed entirely through its app, plus a fluke empresas offering of business phone lines, virtual lines, voice agents and a web platform (empresa.flu.ke) for buying, assigning, pausing and cancelling company lines. No public developer API or documentation was found on its site.
image: https://media.licdn.com/dms/image/v2/C4D0BAQHCB6AGd4G6pA/company-logo_200_200/company-logo_200_200/0/1630474038017/fluke_operadora_logo?e=2147483647&v=beta&t=8ZK3jfQqa0SZ6uFLTX_D4OMPkoVIIPCyKx_1QH28W48
layout: provider
modified: '2026-12-16'
name: fluke
nav: Providers
network: true
overview: 'fluke is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, Mobile, MVNO, and eSIM.


  fluke''s developer surface includes support, FAQ, and 13 more developer resources.'
plans:
- name: fluke Plans Pricing
  plan_count: 6
  slug: fluke-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: fluke Rate Limits
  slug: fluke-rate-limits
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.39
      facet: regulatory
      mean: 20.4
      score: 11.1
      weight: 0.15
    base: 19.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.95
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.6
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 67.9
    operational_transparency: 9.5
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
  previous_composite: 16.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: fluke Domain Security
  slug: fluke-domain-security
  summary_line: TLSv1.3
slug: fluke
tags:
- Company
- Telecommunications
- Mobile
- MVNO
- eSIM
- Brazil
- B2B
website: https://flu.ke/
---
