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
- group: auth
  href: https://artifacts.apis.io/eli-lilly/security/eli-lilly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eli-lilly-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EliLillyCo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eli-lilly-and-company
- group: company
  title: ''
  type: Website
  url: https://www.lilly.com
- group: company
  title: ''
  type: Blog
  url: https://www.lilly.com/news/stories
created: '2026-03-21'
description: Eli Lilly and Company is a Fortune 500 global pharmaceutical company that discovers, develops, manufactures, and sells human pharmaceutical products in therapeutic areas including diabetes, oncology, immunology, and neuroscience. Eli Lilly does not currently publish a public developer API portal; the company exposes selected machine learning models through its Lilly TuneLab platform to partner biotechs but does not offer general purpose, self-serve APIs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eli-lilly.png
layout: provider
modified: '2026-04-28'
name: Eli Lilly
nav: Providers
network: true
overview: 'Eli Lilly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Pharmaceuticals, and Life Sciences.


  Eli Lilly''s developer surface includes engineering blog and 4 more developer resources.'
press:
- date: ''
  title: Lilly launches TuneLab platform to give biotechnology ...
  url: https://investor.lilly.com/news-releases/news-release-details/lilly-launches-tunelab-platform-give-biotechnology-companies
- date: ''
  title: Lilly TuneLab™ X revvity signals
  url: https://www.instagram.com/p/DVRUXlblBrz/
- date: ''
  title: Insilico Medicine Announces Global R&D Collaboration ...
  url: https://insilico.com/news/uiy12zcjg1-insilico-medicine-announces-global-rampd
- date: ''
  title: Insilico Medicine Announces Global R&D Collaboration ...
  url: https://www.prnewswire.com/news-releases/insilico-medicine-announces-global-rd-collaboration-with-lilly-302727884.html
- date: ''
  title: NVIDIA and Lilly Announce Co-Innovation AI Lab to Reinvent ...
  url: https://investor.lilly.com/news-releases/news-release-details/nvidia-and-lilly-announce-co-innovation-ai-lab-reinvent-drug
random_paper: 29
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.47
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 4.8
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eli-lilly/eli-lilly-2026-07-25T213138.png
security:
- kind: domain-security
  name: Eli Lilly Domain Security
  slug: eli-lilly-domain-security
  summary_line: TLSv1.3 · DMARC
slug: eli-lilly
tags:
- Fortune 500
- Pharmaceuticals
- Life Sciences
website: https://www.lilly.com
---
