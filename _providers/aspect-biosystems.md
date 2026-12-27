---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/aspect-biosystems/security/aspect-biosystems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aspect-biosystems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aspectbiosystems.com/
- group: company
  title: ''
  type: About
  url: https://aspectbiosystems.com/about
- group: other
  title: ''
  type: Technology
  url: https://aspectbiosystems.com/technology
- group: operate
  title: ''
  type: Contact
  url: https://aspectbiosystems.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aspectbiosystems.com/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://aspectbiosystems.com/careers
- group: company
  title: ''
  type: News
  url: https://aspectbiosystems.com/news-resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aspectbiosystems
- group: company
  title: ''
  type: LinkedIn
  url: https://ca.linkedin.com/company/aspect-biosystems
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC2VA_o9ifVNxAEVoI73j8tA
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/aspect-biosystems-stock
- group: agent
  href: https://artifacts.apis.io/aspect-biosystems/llms/aspect-biosystems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aspect-biosystems-llms.txt
- group: other
  href: https://artifacts.apis.io/aspect-biosystems/privacy/aspect-biosystems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aspect-biosystems-privacy-policy.yml
created: '2026-08-02'
description: 'Aspect Biosystems is a Vancouver, British Columbia biotechnology company developing Bioprinted Tissue Therapeutics — implantable, allogeneic living tissues designed to replace, repair, or supplement biological function in the body. Spun out of an interdisciplinary medicine-and-engineering collaboration at the University of British Columbia in 2013, the company operates a self-described full-stack tissue therapeutic platform that integrates proprietary AI-powered microfluidic bioprinting, computational tissue design tools, therapeutic and hypoimmune-engineered cells, and advanced biomaterials. Its clinical pipeline targets metabolic and endocrine disease, led by pancreatic tissue programs for type 1 diabetes and programs in rare endocrine disorders and liver disease. Aspect has raised more than US$350M, including a US$115M Series B, and holds partnerships with Novo Nordisk (announced 2023, valued at over US$2.6B in milestones) and the governments of Canada and British Columbia.
  It is a private, pre-commercial therapeutics developer: it publishes no public developer portal, API documentation, SDKs, or machine-readable API contract.'
image: https://aspectbiosystems.com/_images/content/Tamer_Graphic_v5.svg
layout: provider
modified: '2026-08-02'
name: Aspect Biosystems
nav: Providers
network: true
overview: 'Aspect Biosystems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Regenerative Medicine, and Bioprinting.


  Aspect Biosystems'' developer surface includes product news, YouTube channel, and 12 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 8.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.8
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.8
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
screenshot: https://apis.io/screenshots/aspect-biosystems/aspect-biosystems-2026-08-07T161801.png
security:
- kind: domain-security
  name: Aspect Biosystems Domain Security
  slug: aspect-biosystems-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aspect-biosystems
tags:
- Company
- Biotechnology
- Life Sciences
- Regenerative Medicine
- Bioprinting
- Tissue Engineering
- Cell Therapy
- Healthcare
- Canada
website: https://aspectbiosystems.com/
---
