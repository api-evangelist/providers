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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/aavantgardebio/security/aavantgardebio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aavantgardebio-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://www.aavantgarde.com/en/
- group: company
  title: ''
  type: About
  url: https://www.aavantgarde.com/en/about/
- group: company
  title: ''
  type: Blog
  url: https://www.aavantgarde.com/en/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aavantgarde.com/en/privacy-notice/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aavantgarde-bio
- group: agent
  href: https://artifacts.apis.io/aavantgardebio/well-known/aavantgardebio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aavantgardebio-well-known.yml
- group: auth
  href: https://artifacts.apis.io/aavantgardebio/well-known/aavantgardebio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aavantgardebio-security.txt
- group: design
  href: https://artifacts.apis.io/aavantgardebio/conformance/aavantgardebio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aavantgardebio-conformance.yml
- group: auth
  href: https://artifacts.apis.io/aavantgardebio/security/aavantgardebio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aavantgardebio-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/aavantgardebio/llms/aavantgardebio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aavantgardebio-llms.txt
- group: other
  href: https://artifacts.apis.io/aavantgardebio/privacy/aavantgardebio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aavantgardebio-privacy-policy.yml
coverage:
  checked: '2026-09-05'
  detail: AAVantgarde Bio is a clinical-stage gene therapy company whose product is an investigational AAV vector, not software — the corporate site has no developer section at all (nav is About / Innovation / Clinical Trials / For Patients / News / Careers / Contact), api., developer., docs., status. and trust. subdomains are all NXDOMAIN, there is no GitHub organization, and the only machine-readable documents the site serves are the OpenID discovery and JWKS files its Umbraco CMS emits for website-member sign-in.
  evidence:
  - status: 200
    url: https://www.aavantgarde.com/en/
  - status: 404
    url: https://www.aavantgarde.com/llms.txt
  - status: 404
    url: https://www.aavantgarde.com/.well-known/api-catalog
  - status: 404
    url: https://www.aavantgarde.com/.well-known/agent-card.json
  - status: 200
    url: https://www.aavantgarde.com/.well-known/openid-configuration
  - status: 404
    url: https://api.github.com/orgs/aavantgarde-bio
  reason: not-a-software-company
  state: none
created: '2026-09-05'
description: AAVantgarde Bio is a clinical-stage biotechnology company headquartered in Milan, Italy, developing next-generation adeno-associated virus (AAV) gene therapies for inherited retinal diseases with high unmet need. Founded in 2021 by Prof. Alberto Auricchio, the company has built two proprietary vector platforms — dual hybrid and dual intein — that overcome the DNA cargo capacity limit of a single AAV vector by splitting a large expression cassette across two AAV8 vectors that recombine inside the target cell. Its lead programs are AAVB-081 for retinitis pigmentosa due to Usher syndrome type 1B (LUCE-1 Phase 1/2, the first dual AAV gene therapy tested clinically in an ocular indication) and AAVB-039 for ABCA4-associated Stargardt disease (CELESTE Phase 1/2), which holds FDA Fast Track and Orphan Drug designation. The company raised a EUR 61 million Series A and closed a USD 141 million Series B. AAVantgarde publishes no public API, developer program or machine-readable contract;
  this profile records what its public web surface actually serves.
image: https://www.aavantgarde.com/assets/img/AavantgardeBio-logo.svg
layout: provider
modified: '2026-09-05'
name: AAVantgarde Bio
nav: Providers
network: true
overview: 'AAVantgarde Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Gene Therapy, Life Sciences, and Pharmaceuticals.


  AAVantgarde Bio''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.34
      facet: regulatory
      mean: 12.1
      score: 21.0
      weight: 0.15
    base: 13.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.38
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  previous_composite: 14.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aavantgardebio/aavantgardebio-2026-10-11T092354.png
security:
- kind: domain-security
  name: AAVantgarde Bio Domain Security
  slug: aavantgardebio-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: AAVantgarde Bio Vulnerability Disclosure
  slug: aavantgardebio-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: aavantgardebio
tags:
- Company
- Biotechnology
- Gene Therapy
- Life Sciences
- Pharmaceuticals
- Clinical Trials
- Ophthalmology
- Rare Disease
- Healthcare
- Italy
website: https://www.aavantgarde.com/en/
---
