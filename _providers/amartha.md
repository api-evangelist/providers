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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: build
  href: https://artifacts.apis.io/amartha/packages/amartha-packages.yml
  title: ''
  type: SDKs
  url: packages/amartha-packages.yml
- group: build
  href: https://artifacts.apis.io/amartha/packages/amartha-packages.yml
  title: ''
  type: Packages
  url: packages/amartha-packages.yml
- group: auth
  href: https://artifacts.apis.io/amartha/well-known/amartha-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amartha-security.txt
- group: agent
  href: https://artifacts.apis.io/amartha/well-known/amartha-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amartha-well-known.yml
- group: other
  href: https://artifacts.apis.io/amartha/hosts/amartha-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amartha-hosts.yml
- group: build
  href: https://artifacts.apis.io/amartha/integrations/amartha-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amartha-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amartha/vendors/amartha-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amartha-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://amartha.com/security
- group: auth
  href: https://artifacts.apis.io/amartha/security/amartha-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amartha-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amartha/security/amartha-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amartha-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://amartha.com/en
- group: company
  title: ''
  type: About
  url: https://amartha.com/en/about-us/
- group: company
  title: ''
  type: Blog
  url: https://amartha.com/en/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://faq.amartha.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://amartha.com/en/syarat-dan-ketentuan
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://amartha.com/en/kebijakan-privasi
- group: company
  title: ''
  type: Careers
  url: https://amartha.com/en/karir
- group: commercial
  href: https://artifacts.apis.io/amartha/terms/amartha-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amartha-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amartha/privacy/amartha-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amartha-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amartha/eligibility/amartha-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amartha-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amartha/ai-preferences/amartha-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amartha-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amartha/data-license/amartha-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amartha-data-license.yml
coverage:
  checked: '2026-12-07'
  detail: Attempts to retrieve OpenAPI specs from api.amartha.com returned no response, and no documentation host providing a spec was found.
  evidence:
  - status: no response
    url: https://api.amartha.com/openapi.json
  - status: no response
    url: https://api.amartha.com/openapi.yaml
  - status: no response
    url: https://api.amartha.com/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-08-06'
description: Amartha (PT Amartha Mikro Fintek, operating as Amartha Financial Group) is an Indonesian technology company founded in 2010 that builds digital financial infrastructure for the grassroots economy, connecting micro-entrepreneurs — predominantly women running micro and small businesses in rural villages — with affordable working capital from retail and institutional funders. Its consumer and agent brands include Amartha Prosper (investment), Celengan (savings), Modal (group loans), AmarthaLink (agent network) and the AmarthaFin mobile app for payments and bill purchase, alongside two business lines — Institutional Investments and Embedded Lending — that let banks, non-bank financial institutions, insurers and technology partners channel loans to Amartha borrowers. The company is headquartered at Amartha Village in South Jakarta, and runs its social impact programs through Amartha.org.
image: https://amartha.com/logo.svg
layout: provider
modified: '2026-08-06'
name: Amartha
nav: Providers
network: true
overview: 'Amartha is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Lending, and Microfinance.


  Amartha''s developer surface includes engineering blog and 21 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 19.5
      score: 24.1
      weight: 0.15
    base: 16.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.0
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 17.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amartha/amartha-2026-08-07T161308.png
security:
- kind: domain-security
  name: Amartha Domain Security
  slug: amartha-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amartha Vulnerability Disclosure
  slug: amartha-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: amartha
tags:
- Company
- Financial Services
- Fintech
- Lending
- Microfinance
- Peer-to-Peer Lending
- Financial Inclusion
- Payments
- Indonesia
website: https://amartha.com/en
---
