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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/prostack-uk/security/prostack-uk-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/prostack-uk-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/prostack-uk/llms/prostack-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prostack-uk-llms.txt
- group: auth
  href: https://artifacts.apis.io/prostack-uk/well-known/prostack-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/prostack-uk-security.txt
- group: auth
  href: https://artifacts.apis.io/prostack-uk/well-known/prostack-uk-partners-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/prostack-uk-partners-security.txt
- group: auth
  href: https://artifacts.apis.io/prostack-uk/well-known/prostack-uk-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/prostack-uk-api-security.txt
- group: agent
  href: https://artifacts.apis.io/prostack-uk/well-known/prostack-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prostack-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/prostack-uk/hosts/prostack-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prostack-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/prostack-uk/vendors/prostack-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prostack-uk-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://prostack.uk/portal/index.php?rp=/login
- group: auth
  href: https://artifacts.apis.io/prostack-uk/security/prostack-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/prostack-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/prostack-uk/security/prostack-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prostack-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prostack.uk/
- group: company
  title: ''
  type: Blog
  url: https://prostack.uk/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prostack.uk/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prostack.uk/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.prostack.host/
coverage:
  checked: '2026-11-22'
  detail: Prostack provides managed hosting services but does not expose a public API; the documentation page returns 404.
  evidence:
  - status: 404
    url: https://prostack.uk/docs/
  reason: tenant-only
  state: none
created: '2026-11-22'
description: Prostack, founded in 2016, provides UK‑based managed hosting solutions tailored for digital agencies and e‑commerce businesses. Their in‑house platform offers cloud, dedicated, shared, and reseller hosting with 24/7 human support, SLA guarantees, free migrations, and security features such as firewalls and backups. Based in Stevenage, England, Prostack emphasizes personal service, performance monitoring, and a commitment to sustainability and compliance.
image: https://prostack.uk/images/blog/content/social-image.png
layout: provider
modified: '2026-11-22'
name: Prostack
nav: Providers
network: true
overview: 'Prostack is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hosting, Managed Service, United Kingdom, Digital Agencies, and E-Commerce.


  Prostack''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 15.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.54
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Prostack Domain Security
  slug: prostack-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Prostack Vulnerability Disclosure
  slug: prostack-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: prostack-uk
tags:
- Hosting
- Managed Service
- United Kingdom
- Digital Agencies
- E-Commerce
website: https://prostack.uk/
---
