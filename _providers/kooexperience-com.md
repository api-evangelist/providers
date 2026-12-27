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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/kooexperience-com/security/kooexperience-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/kooexperience-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/kooexperience-com/llms/kooexperience-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kooexperience-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/kooexperience-com/well-known/kooexperience-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kooexperience-com-security.txt
- group: agent
  href: https://artifacts.apis.io/kooexperience-com/well-known/kooexperience-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kooexperience-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kooexperience-com/hosts/kooexperience-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kooexperience-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kooexperience-com/vendors/kooexperience-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kooexperience-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kooexperience.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kooexperience.com/privacy.html
- group: company
  title: ''
  type: Blog
  url: https://kooexperience.com/blog/
- group: auth
  href: https://artifacts.apis.io/kooexperience-com/security/kooexperience-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kooexperience-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kooexperience-com/security/kooexperience-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kooexperience-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kooexperience.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://kooexperience.com/
  reason: no-developer-program
  state: none
created: '2026-11-13'
description: Haoming Koo is a Senior Software Development Engineer (AI Agentic) at AMD and an AI Singapore Certified AI Engineer building reliable production AI systems. He focuses on creating robust AI applications, integrating retrieval‑augmented generation, agents, and evaluation pipelines, and shares his expertise through open‑source projects and technical writing.
image: https://kooexperience.com/assets/og-image.png
layout: provider
modified: '2026-11-13'
name: Haoming Koo
nav: Providers
network: true
overview: 'Haoming Koo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Engineering, Singapore, and Software.


  Haoming Koo''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.94
      facet: regulatory
      mean: 15.1
      score: 21.4
      weight: 0.15
    base: 11.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.65
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kooexperience-com/kooexperience-com-2026-12-08T223331.png
security:
- kind: domain-security
  name: Haoming Koo Domain Security
  slug: kooexperience-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Haoming Koo Vulnerability Disclosure
  slug: kooexperience-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kooexperience-com
tags:
- Company
- Artificial Intelligence
- Engineering
- Singapore
- Software
website: https://kooexperience.com/
---
