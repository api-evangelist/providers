---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Kisee is an open-source HTTP API server published by Melty Group that exchanges valid username/password pairs for JSON Web Tokens, and nothing else. It is self-hosted software, not a Melty-operated pu
  name: Kisee — Identity Provider Server
  slug: melty-kisee
- description: Pasee is an open-source HTTP API server published by Melty Group that layers group and user management over one or more identity providers — one or many Kisee instances plus external providers such as
  name: Pasee — Identity Management Server
  slug: melty-pasee
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/melty/security/melty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/melty-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.melty.fr/
- group: company
  title: ''
  type: Blog
  url: https://www.melty.fr/actu/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.melty.fr/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/meltygroup
- group: operate
  title: ''
  type: Support
  url: https://www.melty.fr/nous-contacter
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.melty.fr/mentions-legales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reworldmedia.com/mentions-legales/politique-des-donnees-a-caractere-personnel-et-cookies
- group: build
  href: https://artifacts.apis.io/melty/packages/melty-packages.yml
  title: ''
  type: Packages
  url: packages/melty-packages.yml
- group: agent
  href: https://artifacts.apis.io/melty/llms/melty-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/melty-llms.txt
- group: design
  href: https://artifacts.apis.io/melty/lifecycle/melty-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/melty-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/melty/plans/melty-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/melty-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/melty/rate-limits/melty-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/melty-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/melty/conformance/melty-conformance.yml
  title: ''
  type: Conformance
  url: conformance/melty-conformance.yml
- group: auth
  href: https://artifacts.apis.io/melty/authentication/melty-authentication.yml
  title: ''
  type: Authentication
  url: authentication/melty-authentication.yml
- group: design
  href: https://artifacts.apis.io/melty/conventions/melty-conventions.yml
  title: ''
  type: Conventions
  url: conventions/melty-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/melty/terms/melty-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/melty-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/melty/privacy/melty-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/melty-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/melty/data-license/melty-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/melty-data-license.yml
coverage:
  checked: '2026-08-17'
  detail: melty.fr is a WordPress consumer media site with no developer portal at all, and the only two documented HTTP APIs the company ever published — the self-hosted Kisee and Pasee identity servers on readthedocs — ship no OpenAPI, AsyncAPI, GraphQL SDL, Postman collection or JSON Schema in any of the 7 meltygroup GitHub repositories.
  evidence:
  - status: 404
    url: https://www.melty.fr/openapi.json
  - status: 404
    url: https://www.melty.fr/.well-known/agent-card.json
  - status: 200
    url: https://kisee.readthedocs.io/en/latest/
  - status: 200
    url: https://api.github.com/repos/meltygroup/kisee/git/trees/HEAD?recursive=1
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-08-17'
description: Melty is a French digital media brand for youth culture — news and entertainment coverage of series, cinema, television, celebrity, gaming and lifestyle aimed at a 15-34 audience. Founded in 2008 in Paris and operated by EEPLE SAS, Melty was a Serena Capital portfolio company before Reworld Media acquired 100% of the business in a distressed M&A process completed in 2021-2022; melty.fr is now published by EEPLE within Groupe Reworld Media and monetised through advertising and native content rather than software licensing. Melty publishes no developer program, no public API product and no machine-readable API contract. Its only public developer surface is the meltygroup GitHub organisation, which carries the identity servers Kisee and Pasee — MIT-licensed, self-hosted Python HTTP API servers written in-house and released to PyPI, last published in 2021.
image: https://www.melty.fr/wp-content/uploads/meltyfr/2023/06/melty-logo.jpg
layout: provider
modified: '2026-08-17'
name: Melty
nav: Providers
network: true
overview: 'Melty is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Media, Publishing, and News.


  Melty''s developer surface includes engineering blog, support, authentication, and 16 more developer resources.'
plans:
- name: Melty Plans Pricing
  plan_count: 0
  slug: melty-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Melty Rate Limits
  slug: melty-rate-limits
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 18.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.43
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 19.4
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/melty/melty-2026-09-02T150503.png
security:
- kind: authentication
  name: Melty Authentication
  slug: melty-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Melty Domain Security
  slug: melty-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: melty
tags:
- Company
- Consumer
- Media
- Publishing
- News
- Entertainment
- France
- Advertising
- Open Source
- Identity
website: https://www.melty.fr/
---
