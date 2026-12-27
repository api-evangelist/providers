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
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/valthos/security/valthos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valthos-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/valthos/llms/valthos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/valthos-llms.txt
- group: company
  title: ''
  type: Website
  url: https://valthos.com
- group: company
  title: ''
  type: Blog
  url: https://valthos.com/blog/intro
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/valthos
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ValthosTech
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/valthos
- group: company
  title: ''
  type: News
  url: https://www.bloomberg.com/news/articles/2025-10-24/openai-backs-a-new-venture-trying-to-thwart-ai-bio-attacks
created: '2026-07-17'
description: Valthos is a New York City-based biodefense company developing frontier AI systems that identify biological threats and design medical countermeasures in real time. The company emerged from stealth in October 2025 with $30 million in backing from the OpenAI Startup Fund, Lux Capital, and Founders Fund, with a founding team drawn from Palantir, DeepMind, the Broad Institute, and the Arc Institute. Valthos is building AI-powered biodefense infrastructure to rapidly analyze biological sequences and update medicines at scale for experts in government and the life sciences. The company does not yet publish a public API, developer portal, or open-source surface.
features:
- 'Sector: Biodefense / defense-bio (AI for biological threat identification and medical countermeasures)'
- 'Mission: any threat to human health can be immediately identified and neutralized'
- 'Emerged from stealth: October 2025'
- 'Funding: $30 million from the OpenAI Startup Fund, Lux Capital, and Founders Fund'
- 'Founding team origins: Palantir, DeepMind, Broad Institute, Arc Institute'
- 'HQ: New York City, NY (San Francisco secondary for select roles)'
- 'Hiring (Jul 2026): software, applied AI, computational biology, forward-deployed, product engineering roles in New York'
- 'Public API surface: none published as of 2026-07-21'
image: https://valthos.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Valthos
nav: Providers
network: true
overview: 'Valthos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defense Bio, Biodefense, Biosecurity, and Artificial Intelligence.


  Valthos'' developer surface includes engineering blog, product news, and 6 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 12.1
      score: 3.4
      weight: 0.15
    base: 6.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.87
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/valthos/valthos-2026-09-02T165336.png
security:
- kind: domain-security
  name: Valthos Domain Security
  slug: valthos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: valthos
tags:
- Company
- Defense Bio
- Biodefense
- Biosecurity
- Artificial Intelligence
- Medical Countermeasures
- Life Sciences
- National Security
- New York
website: https://valthos.com
---
