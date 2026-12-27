---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/txone-networks/security/txone-networks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/txone-networks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.txone.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.txone.com/
- group: operate
  title: ''
  type: Support
  url: https://www.txone.com/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.txone.com/
- group: company
  title: ''
  type: Blog
  url: https://www.txone.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TXOne-Networks
- group: start
  title: ''
  type: Login
  url: https://my.txone.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.txone.com/legal/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.txone.com/legal/terms-of-use/
- group: auth
  title: ''
  type: Security
  url: https://www.txone.com/legal/disclosure-policy/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://www.txone.com/legal/security-policy/
- group: agent
  href: https://artifacts.apis.io/txone-networks/llms/txone-networks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/txone-networks-llms.txt
- group: auth
  href: https://artifacts.apis.io/txone-networks/security/txone-networks-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/txone-networks-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/txone-networks/conformance/txone-networks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/txone-networks-conformance.yml
- group: auth
  href: https://artifacts.apis.io/txone-networks/conformance/txone-networks-conformance.yml
  title: ''
  type: Compliance
  url: conformance/txone-networks-conformance.yml
- group: operate
  href: https://artifacts.apis.io/txone-networks/changelog/txone-networks-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/txone-networks-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/txone-networks/plans/txone-networks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/txone-networks-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/txone-networks/rate-limits/txone-networks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/txone-networks-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/txone-networks/packages/txone-networks-packages.yml
  title: ''
  type: Packages
  url: packages/txone-networks-packages.yml
- group: commercial
  href: https://artifacts.apis.io/txone-networks/terms/txone-networks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/txone-networks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/txone-networks/privacy/txone-networks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/txone-networks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/txone-networks/eligibility/txone-networks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/txone-networks-eligibility.yml
coverage:
  checked: '2026-09-01'
  detail: TXOne ships real REST APIs - its own SageOne 2.1 release note says "OpenAPI Support ... Refer to SageOne OpenAPI (1.0) for full details" - but every console that serves one (SageOne/Sennin, StellarOne, EdgeOne) is a customer-deployed on-premises appliance, so the spec, the base URL and the API reference exist only inside a licensed tenant; www.txone.com serves no /api, /developers or /pricing page and the 216-article public Help Center contains zero API articles.
  evidence:
  - status: 200
    url: https://help.txone.com/docs/txone-sageone-21-is-now-available
  - status: 404
    url: https://www.txone.com/developers
  - status: 404
    url: https://www.txone.com/api
  - status: 404
    url: https://www.txone.com/openapi.json
  - status: 404
    url: https://www.txone.com/.well-known/agent-card.json
  reason: customer-only-docs
  state: gated
created: '2026-09-01'
description: TXOne Networks is an operations-first OT (operational technology) cybersecurity company headquartered in Taipei, Taiwan, founded in 2019 as a joint venture between Trend Micro and Moxa and now operating independently. It protects industrial control systems, production floors and critical infrastructure with a prevention-first architecture designed to deploy without production downtime. The TXOne Complete portfolio unifies Edge (EdgeIPS Pro, EdgeFire, EdgeOne network security), Stellar (Stellar Protect, Stellar Discover, StellarOne endpoint protection), Element (Portable Inspector, Safe Port, ElementOne security inspection) and Sennin (SenninRecon, SenninOne, SageOne discovery, assessment and strategic governance), powered by CPSDR behavioral detection, TXODI deep packet inspection across 180+ industrial protocols, and VSAR operational-context vulnerability scoring. Products are delivered as customer-deployed appliances and on-premises management consoles rather than a public
  multi-tenant cloud service, so the REST/OpenAPI surfaces those consoles expose (SageOne OpenAPI 1.0 for asset management, health checks and vulnerability data; the StellarOne open API; EdgeOne API management) are reachable only inside a customer's own deployment. TXOne publishes no public developer portal, API reference or pricing page.
image: https://www.txone.com/icon.png
layout: provider
modified: '2026-09-01'
name: TXOne Networks
nav: Providers
network: true
overview: 'TXOne Networks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Operational Technology, and Industrial Control Systems.


  TXOne Networks'' developer surface includes documentation, support, engineering blog, changelog, and 19 more developer resources.'
plans:
- name: TXOne Networks Plans Pricing
  plan_count: 0
  slug: txone-networks-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: TXOne Networks Rate Limits
  slug: txone-networks-rate-limits
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 23.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.04
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 26.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/txone-networks/txone-networks-2026-09-02T164645.png
security:
- kind: domain-security
  name: TXOne Networks Domain Security
  slug: txone-networks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TXOne Networks Vulnerability Disclosure
  slug: txone-networks-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: txone-networks
tags:
- Company
- Security
- Cybersecurity
- Operational Technology
- Industrial Control Systems
- Critical Infrastructure
- Endpoint Security
- Network Security
- Vulnerability Management
- Manufacturing
website: https://www.txone.com/
---
