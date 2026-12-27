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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.phasecraft.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/phasecraft
- group: other
  title: ''
  type: Research
  url: https://www.phasecraft.io/research
- group: operate
  title: ''
  type: Support
  url: https://www.phasecraft.io/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.phasecraft.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.phasecraft.io/terms-of-use
- group: auth
  href: https://artifacts.apis.io/phasecraft/security/phasecraft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phasecraft-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/phasecraft/llms/phasecraft-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/phasecraft-llms.txt
- group: commercial
  href: https://artifacts.apis.io/phasecraft/terms/phasecraft-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/phasecraft-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/phasecraft/privacy/phasecraft-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/phasecraft-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/phasecraft/eligibility/phasecraft-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/phasecraft-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/phasecraft/ai-preferences/phasecraft-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/phasecraft-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/phasecraft/data-license/phasecraft-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/phasecraft-data-license.yml
created: '2026-07-17'
description: Phasecraft is a quantum algorithms company building software that combines classical and quantum computing to solve real-world problems in materials discovery, advanced biochemistry, and optimization. Its algorithms are engineered to run efficiently across multiple quantum hardware platforms, and its published results include scalable approaches to the Fermi-Hubbard model and QAOA-based optimization. Founded by Profs. Ashley Montanaro (CEO) and Toby Cubitt (CTO), the company operates from London, Bristol, and Washington DC, and is backed by Playground Global. Phasecraft exposes no public developer API; its programmatic surface is limited to open research code on GitHub and two interactive web tools (a materials database and an optimization graph library).
image: https://framerusercontent.com/images/F3pzaH3tv1rtpJgI6FmHlMI7M.jpg
layout: provider
modified: '2026-07-20'
name: Phasecraft
nav: Providers
network: true
overview: 'Phasecraft is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compute, Quantum Computing, Quantum Algorithms, and Materials Discovery.


  Phasecraft''s developer surface includes support and 12 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.82
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 12.8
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
screenshot: https://apis.io/screenshots/phasecraft/phasecraft-2026-09-02T151140.png
security:
- kind: domain-security
  name: Phasecraft Domain Security
  slug: phasecraft-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: phasecraft
tags:
- Company
- Compute
- Quantum Computing
- Quantum Algorithms
- Materials Discovery
- Optimization
- Deep Tech
website: https://www.phasecraft.io/
---
