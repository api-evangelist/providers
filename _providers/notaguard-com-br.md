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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/notaguard-com-br/llms/notaguard-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/notaguard-com-br-llms.txt
- group: other
  href: https://artifacts.apis.io/notaguard-com-br/hosts/notaguard-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/notaguard-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/notaguard-com-br/vendors/notaguard-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/notaguard-com-br-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.notaguard.com.br/auth/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/notaguard
- group: auth
  href: https://artifacts.apis.io/notaguard-com-br/security/notaguard-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notaguard-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://notaguard.com.br/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://notaguard.com.br/desenvolvedores
- group: docs
  title: ''
  type: Documentation
  url: https://notaguard.com.br/desenvolvedores
- group: docs
  title: ''
  type: APIReference
  url: https://notaguard.com.br/desenvolvedores/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://notaguard.com.br/privacidade
- group: commercial
  title: ''
  type: TermsOfService
  url: https://notaguard.com.br/termos
- group: operate
  title: ''
  type: Support
  url: https://notaguard.com.br/suporte
- group: commercial
  title: ''
  type: Pricing
  url: https://notaguard.com.br/planos
coverage:
  checked: '2026-11-19'
  detail: Developer portal pages are HTML rendered by JavaScript with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://notaguard.com.br/desenvolvedores
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: NotaGuard Tecnologia Ltda provides a platform to organize and monitor electronic fiscal documents such as NF-e, CT-e and NFS-e for Brazilian companies. It offers automatic SEFAZ queries, batch emission, monitoring, manifestation, and integration via APIs and MCP, targeting accounting offices, transporters, retailers and service providers. The solution includes digital certificate management, customizable plans, and compliance with LGPD.
image: https://notaguard.com.br/images/og-home.png
layout: provider
modified: '2026-11-19'
name: NotaGuard Tecnologia Ltda
nav: Providers
network: true
overview: 'NotaGuard Tecnologia Ltda is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Accounting, Tax, and Brazil.


  NotaGuard Tecnologia Ltda''s developer surface includes documentation, API reference, support, pricing, and 10 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.62
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 55.4
    operational_transparency: 4.8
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
  previous_composite: 18.6
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: NotaGuard Tecnologia Ltda Domain Security
  slug: notaguard-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: notaguard-com-br
tags:
- Company
- Finance
- Accounting
- Tax
- Brazil
- Software-as-a-Service
website: https://notaguard.com.br/
---
