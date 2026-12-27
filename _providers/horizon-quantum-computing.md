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
- group: company
  title: ''
  type: Website
  url: https://www.horizonquantum.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.horizonquantum.com/product/early-access
- group: company
  title: ''
  type: Blog
  url: https://www.horizonquantum.com/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://www.horizonquantum.com/company/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.horizonquantum.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.horizonquantum.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/horizon-quantum-computing/security/horizon-quantum-computing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/horizon-quantum-computing-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/horizon-quantum-computing/llms/horizon-quantum-computing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/horizon-quantum-computing-llms.txt
- group: commercial
  href: https://artifacts.apis.io/horizon-quantum-computing/terms/horizon-quantum-computing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/horizon-quantum-computing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/horizon-quantum-computing/privacy/horizon-quantum-computing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/horizon-quantum-computing-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/horizon-quantum-computing/eligibility/horizon-quantum-computing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/horizon-quantum-computing-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/horizon-quantum-computing/ai-preferences/horizon-quantum-computing-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/horizon-quantum-computing-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/horizon-quantum-computing/data-license/horizon-quantum-computing-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/horizon-quantum-computing-data-license.yml
created: '2026-07-17'
description: Horizon Quantum Computing is a Singapore-based quantum software company founded in 2018 by Dr. Joe Fitzsimons. It builds software infrastructure for quantum applications, centered on Triple Alpha, an integrated development environment that lets developers write hardware-agnostic quantum programs at multiple levels of abstraction and deploy them to quantum processors. Triple Alpha's final workflow step packages a program and deploys it as an API so developers can invoke quantum backends from Python scripts, web pages, and other technologies. Horizon operates its own quantum computing testbed at its Singapore headquarters and supports a range of external quantum processors, aiming to bridge the gap between today's quantum hardware and real-world applications. The company does not currently publish a public developer API, OpenAPI specification, or client SDK; API-based program deployment is offered to early-access users of the Triple Alpha platform.
image: https://horizon-v2.cdn.prismic.io/horizon-v2/aYElUd0YXLCxVSCT_logo-triple-alpha-framed.svg
layout: provider
modified: '2026-07-19'
name: Horizon Quantum Computing
nav: Providers
network: true
overview: 'Horizon Quantum Computing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quantum Computing, Quantum Software, Developer Tools, and Integrated Development Environment.


  Horizon Quantum Computing''s developer surface includes signup flow, engineering blog, support, and 10 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.8
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 14.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/horizon-quantum-computing/horizon-quantum-computing-2026-07-25T221427.png
security:
- kind: domain-security
  name: Horizon Quantum Computing Domain Security
  slug: horizon-quantum-computing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: horizon-quantum-computing
tags:
- Company
- Quantum Computing
- Quantum Software
- Developer Tools
- Integrated Development Environment
- Compilers
- Deep Tech
- Singapore
website: https://www.horizonquantum.com/
---
