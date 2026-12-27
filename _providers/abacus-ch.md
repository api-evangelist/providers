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
- description: Abacus provides Swiss ERP solutions; API details are not publicly documented.
  name: Abacus ERP
  slug: abacus-erp
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/abacus-ch/well-known/abacus-ch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/abacus-ch-security.txt
- group: auth
  href: https://artifacts.apis.io/abacus-ch/well-known/abacus-ch-abacus-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/abacus-ch-abacus-security.txt
- group: agent
  href: https://artifacts.apis.io/abacus-ch/well-known/abacus-ch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/abacus-ch-well-known.yml
- group: other
  href: https://artifacts.apis.io/abacus-ch/hosts/abacus-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/abacus-ch-hosts.yml
- group: other
  href: https://artifacts.apis.io/abacus-ch/vendors/abacus-ch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/abacus-ch-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.abacus.ch/
- group: auth
  title: ''
  type: Security
  url: https://www.abacus.ch/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.abacus.ch/news/medienmitteilungen
- group: start
  title: ''
  type: Login
  url: https://login.abacus.ch/auth/realms/abacus/protocol/openid-connect/auth?response_type=code&client_id=oidc-abahelp&scope=openid%20userid%20profile&state=7QqD61WoN_rvQT1psS0bHa85o5ESNYm6kJVo74i2t5c%3D&redirect_uri=https://help.abacus.ch/login/oauth2/code/abacus&nonce=fMZVEluUhqSy4qLBpTM-sPItpCBhu5mEQEvE8ZOYeII&code_challenge=bw2eEEaqJIaSlcIEBEDzg8iqTMUp1DiZ3_hUu3BqBYc&code_challenge_method=S256
- group: company
  title: ''
  type: Blog
  url: https://www.abacus.ch/blog
- group: auth
  href: https://artifacts.apis.io/abacus-ch/security/abacus-ch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/abacus-ch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/abacus-ch/security/abacus-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abacus-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://abacus.ch/
coverage:
  checked: '2026-10-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts are publicly available despite documentation links.
  evidence:
  - status: 200
    url: https://www.abacus.ch/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: Abacus (Swiss ERP) provides comprehensive business software solutions for Swiss enterprises, covering financial accounting, payroll, human resources, procurement, and production planning. The platform integrates electronic banking, expense management, and analytics, offering cloud‑based ERP tools tailored to the regulatory and multilingual environment of Switzerland.
image: https://www.abacus.ch/_assets/b5b69edae8d1d4ee966272c76001d3f8/Images/abacus_social.jpg
layout: provider
modified: '2026-10-27'
name: Abacus (Swiss ERP)
nav: Providers
network: true
overview: 'Abacus (Swiss ERP) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, ERP, Finance, Human Resources, and Procurement.


  Abacus (Swiss ERP)''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.32
      facet: regulatory
      mean: 18.8
      score: 16.7
      weight: 0.15
    base: 12.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.32
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 69.6
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abacus-ch/abacus-ch-2026-11-03T120136.png
security:
- kind: domain-security
  name: Abacus (Swiss ERP) Domain Security
  slug: abacus-ch-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Abacus (Swiss ERP) Vulnerability Disclosure
  slug: abacus-ch-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: abacus-ch
tags:
- Company
- ERP
- Finance
- Human Resources
- Procurement
- Manufacturing
website: https://abacus.ch/
---
