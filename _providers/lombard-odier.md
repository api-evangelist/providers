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
  href: https://artifacts.apis.io/lombard-odier/llms/lombard-odier-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lombard-odier-llms.txt
- group: auth
  href: https://artifacts.apis.io/lombard-odier/well-known/lombard-odier-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lombard-odier-security.txt
- group: agent
  href: https://artifacts.apis.io/lombard-odier/well-known/lombard-odier-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lombard-odier-well-known.yml
- group: other
  href: https://artifacts.apis.io/lombard-odier/hosts/lombard-odier-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lombard-odier-hosts.yml
- group: other
  href: https://artifacts.apis.io/lombard-odier/vendors/lombard-odier-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lombard-odier-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lombardodier
- group: auth
  href: https://artifacts.apis.io/lombard-odier/security/lombard-odier-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lombard-odier-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lombardodier.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lombardodier.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.lombardodier.com/home/insights.html
- group: operate
  title: ''
  type: Support
  url: https://www.lombardodier.com/home/contact/private-clients.html
- group: start
  title: ''
  type: Login
  url: https://www.lombardodier.com/mylo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lombardodier.com/legal-information
coverage:
  checked: '2026-11-24'
  detail: lombardodier.com and its llms.txt describe private banking and wealth services only; no developer portal, API docs or published contract exists, and gate.lombardodier.com is a client authentication gateway answering 401.
  evidence:
  - status: 200
    url: https://www.lombardodier.com/llms.txt
  - status: 401
    url: https://gate.lombardodier.com/
  - status: 200
    url: https://www.lombardodier.com/home.html
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Lombard Odier is an independent Swiss private bank founded in 1796 and headquartered in Geneva, offering wealth management, private banking, investment management (Lombard Odier Investment Managers, am.lombardodier.com) and financial advisory to high-net-worth clients worldwide. It publishes no public developer program or API documentation; client digital access is via its MyLO e-banking platform.
image: https://www.lombardodier.com/files/live/sites/loportail/files/images/About/LOcom_Share.jpg
layout: provider
modified: '2026-11-24'
name: Lombard Odier
nav: Providers
network: true
overview: 'Lombard Odier is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Private Banking, Wealth Management, and Asset Management.


  Lombard Odier''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 20.4
      score: 14.1
      weight: 0.15
    base: 15.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.46
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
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
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lombard Odier Domain Security
  slug: lombard-odier-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lombard-odier
tags:
- Company
- Banking
- Private Banking
- Wealth Management
- Asset Management
- Financial Services
- Switzerland
website: https://lombardodier.com/
---
