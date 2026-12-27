---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.genomatica.com/'', ''status'': 301, ''note'': ''declared website redirects to https://again.bio/ — a different registrable domain (genomatica.com -> again.bio), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/genomatica/security/genomatica-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genomatica-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.genomatica.com/
- group: company
  title: ''
  type: Blog
  url: https://www.genomatica.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.genomatica.com/feed/
- group: operate
  title: ''
  type: PressReleases
  url: https://www.genomatica.com/press-releases/
- group: other
  title: ''
  type: Products
  url: https://www.genomatica.com/products/
- group: operate
  title: ''
  type: Support
  url: https://www.genomatica.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.genomatica.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.genomatica.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/genomatica
- group: company
  title: ''
  type: Careers
  url: https://www.genomatica.com/careers/
- group: other
  title: Forge Global secondary-market listing
  type: Listing
  url: https://forgeglobal.com/genomatica_stock/
- group: start
  title: Genomatica product portal (third-party Agilis Commerce storefront)
  type: CustomerPortal
  url: https://productportal.genomatica.com/
- group: agent
  href: https://artifacts.apis.io/genomatica/llms/genomatica-llms.txt
  title: API Evangelist generated llms.txt
  type: LLMsTxt
  url: llms/genomatica-llms.txt
- group: other
  href: https://artifacts.apis.io/genomatica/well-known/genomatica-well-known.yml
  title: Contract + well-known discovery probe log
  type: DiscoveryProbe
  url: well-known/genomatica-well-known.yml
created: '2026-08-04'
description: Genomatica (which markets itself as Geno) is a San Diego, California biotechnology and sustainable materials company founded in 1998 that engineers microbes and fermentation processes to make widely used chemical building blocks from plants instead of fossil fuels. Its commercialized process technology covers Geno BDO (bio-based 1,4-butanediol, licensed to partners including BASF and Novamont), Brontide butylene glycol for personal care, Avela (R)-1,3-butanediol, plant-based nylon-6 intermediates developed with lululemon and manufacturing partners such as Hyosung and Sojitz, plus palm-oil alternatives and fragrance building blocks. Genomatica licenses its process technology to chemical producers rather than operating a software platform; as of this profile it publishes no public developer portal, API documentation, machine-readable specification, or agent-facing discovery surface.
image: https://www.genomatica.com/wp-content/uploads/2023/01/geno-brandmark-primary-RGB.png
layout: provider
modified: '2026-08-04'
name: Genomatica
nav: Providers
network: true
overview: 'Genomatica is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Sustainability, Materials, and Chemicals.


  Genomatica''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 6.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.49
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 4.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genomatica/genomatica-2026-08-07T165616.png
security:
- kind: domain-security
  name: Genomatica Domain Security
  slug: genomatica-domain-security
  summary_line: TLSv1.3 · DMARC
slug: genomatica
tags:
- Company
- Biotechnology
- Sustainability
- Materials
- Chemicals
- Manufacturing
- Renewables
- Industrial Biotech
website: https://www.genomatica.com/
---
