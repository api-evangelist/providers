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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/evox-therapeutics/security/evox-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evox-therapeutics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/evox-therapeutics/well-known/evox-therapeutics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evox-therapeutics-well-known.yml
- group: agent
  href: https://artifacts.apis.io/evox-therapeutics/llms/evox-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evox-therapeutics-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.evoxtherapeutics.com
- group: company
  title: ''
  type: About
  url: https://www.evoxtherapeutics.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://www.evoxtherapeutics.com/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.evoxtherapeutics.com/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://www.evoxtherapeutics.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://www.evoxtherapeutics.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/evox-therapeutics-ltd/
created: '2026-07-17'
description: Evox Therapeutics is an Oxford, United Kingdom based biotechnology company developing genetic medicines that expand the reach of gene therapy into the brain to transform the treatment landscape for severe neurodegenerative diseases. Its proprietary ExoEdit platform combines the natural transport capabilities of exosomes with CRISPR-based gene editing to improve the delivery, potency, and safety of genetic treatments for central nervous system disorders such as Rett Syndrome. Evox is a venture backed life-sciences company (investors include GV) and was added to the API Evangelist network as a company profile; it publishes a corporate and scientific website but does not currently expose a public developer API, SDK, or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/evox-therapeutics.png
layout: provider
modified: '2026-07-19'
name: Evox Therapeutics
nav: Providers
network: true
overview: 'Evox Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Biotechnology, Gene Therapy, and Genetic Medicine.


  Evox Therapeutics'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 7.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.61
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/evox-therapeutics/evox-therapeutics-2026-07-25T213816.png
security:
- kind: domain-security
  name: Evox Therapeutics Domain Security
  slug: evox-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: evox-therapeutics
tags:
- Company
- Life Sciences
- Biotechnology
- Gene Therapy
- Genetic Medicine
- Exosomes
- Neurodegenerative Disease
- CRISPR
website: https://www.evoxtherapeutics.com
---
