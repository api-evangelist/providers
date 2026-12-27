---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
  href: https://artifacts.apis.io/kromatid/security/kromatid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kromatid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kromatid.com/
- group: company
  title: ''
  type: Blog
  url: https://kromatid.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://kromatid.com/blog/rss.xml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kromatid.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://kromatid.com/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kromatid
- group: start
  title: ''
  type: CustomerPortal
  url: https://my.kromatid.com/user/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kromatid
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@kromatideducation
- group: company
  title: ''
  type: Careers
  url: https://kromatid.com/careers
- group: commercial
  href: https://artifacts.apis.io/kromatid/plans/kromatid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kromatid-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/kromatid/llms/kromatid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kromatid-llms.txt
- group: other
  href: https://artifacts.apis.io/kromatid/privacy/kromatid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kromatid-privacy-policy.yml
coverage:
  checked: '2026-08-23'
  detail: KromaTiD sells wet-lab dGH reagent kits and single-cell cytogenomics lab services to cell and gene therapy developers, not software — its HubSpot marketing site has no developer section and its only login is a Drupal/Cognidox customer document portal at my.kromatid.com, so every contract-discovery path on both hosts 404s.
  evidence:
  - status: 404
    url: https://kromatid.com/openapi.json
  - status: 404
    url: https://kromatid.com/.well-known/agent-card.json
  - status: 404
    url: https://my.kromatid.com/jsonapi
  - status: 200
    url: https://api.github.com/orgs/kromatid/repos
  - status: 200
    url: https://kromatid.com/
  reason: not-a-software-company
  state: none
created: '2026-08-23'
description: KromaTiD (KROMASURE) is a Boulder, Colorado single-cell analysis life-science tools and services company founded in 2016, built around its proprietary directional Genomic Hybridization (dGH) platform. dGH probes only the parental strand of DNA, which lets it resolve orientation-specific structural variation — inversions, translocations, insertions and other complex rearrangements — cell by cell, at resolutions that next-generation sequencing and conventional FISH cannot reach. The company sells the KROMASURE platform and the dGH in-Site, dGH SCREEN, kBand and PinPoint product lines as kits and as lab services, aimed at cell and gene therapy developers who need insertional-mutagenesis risk assessment, genotoxicity profiling, edit optimization, starting-material and donor qualification, cell-line characterization and batch-release testing for CMC and FDA IND submissions. Its work has also been used by NASA for spaceflight radiation research. KromaTiD publishes no developer program,
  no API documentation and no machine-readable API contract; its only authenticated surface is a Cognidox-backed customer document portal at my.kromatid.com.
image: https://kromatid.com/hs-fs/hubfs/logos/kromatid-logo-master.png
layout: provider
modified: '2026-08-23'
name: KromaTiD
nav: Providers
network: true
overview: 'KromaTiD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Genomics, Biotechnology, Life Sciences, and Cell and Gene Therapy.


  KromaTiD''s developer surface includes engineering blog, support, YouTube channel, and 11 more developer resources.'
plans:
- name: KromaTiD Plans Pricing
  plan_count: 0
  slug: kromatid-plans-pricing
random_paper: 19
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.44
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
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kromatid/kromatid-2026-09-02T150148.png
security:
- kind: domain-security
  name: KromaTiD Domain Security
  slug: kromatid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kromatid
tags:
- Company
- Genomics
- Biotechnology
- Life Sciences
- Cell and Gene Therapy
- Cytogenetics
- Laboratory Services
- Healthcare
- Research
website: https://kromatid.com/
---
