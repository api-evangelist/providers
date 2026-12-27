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
  type: BlogRSS
  url: https://elegenbio.com/feed/
- group: auth
  href: https://artifacts.apis.io/elegen/security/elegen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elegen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elegenbio.com/
- group: start
  title: ENFINIA Ordering Portal
  type: Portal
  url: https://ecommerce.elegen.com/
- group: docs
  title: Elegen Support & Product Documentation
  type: Documentation
  url: https://support.elegenbio.com/
- group: operate
  title: Elegen Help Center
  type: Support
  url: https://support.elegenbio.com/
- group: company
  title: Elegen News
  type: Blog
  url: https://elegenbio.com/news/
- group: build
  title: ElegenBio on GitHub
  type: GitHubOrganization
  url: https://github.com/ElegenBio
- group: commercial
  title: ENFINIA GEN II Pricing
  type: Pricing
  url: https://elegenbio.com/technology/gen-ii-pricing-announcement/
- group: start
  title: ENFINIA Portal Sign Up / Login
  type: SignUp
  url: https://ecommerce.elegen.com/auth/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://elegenbio.com/privacy-policy/
- group: commercial
  title: Terms and Conditions of Sale
  type: TermsOfService
  url: https://support.elegenbio.com/en/kb/terms-and-conditions-of-sale
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/elegenbio/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ElegenBio
- group: agent
  href: https://artifacts.apis.io/elegen/llms/elegen-llms.txt
  title: Elegen llms.txt
  type: LLMsTxt
  url: llms/elegen-llms.txt
- group: other
  href: https://artifacts.apis.io/elegen/privacy/elegen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/elegen-privacy-policy.yml
created: '2026-07-17'
description: Elegen is a synthetic biology company founded in 2017 and headquartered in Menlo Park, California that manufactures high-accuracy synthetic DNA through its proprietary cell-free ENFINIA platform. Rather than relying on traditional cell-based cloning, ENFINIA combines microfluidics, artificial intelligence, and robotics to produce long, clonal-quality, high-complexity DNA at speed and low cost. The ENFINIA product line includes Linear DNA up to 7 kb delivered in 6-8 business days, Plasmid DNA up to 15 kb, and IVT Ready DNA with encoded poly(A) tails for mRNA workflows, each NGS-verified to 99.999% per-base accuracy. Elegen serves researchers and therapeutics developers across mRNA vaccines, cell and gene therapy, CRISPR genome editing, and protein expression. Customers submit and order sequences through the online ENFINIA ordering portal; Elegen does not currently publish a public developer API. The company is backed by a16z Bio + Health, KdT Ventures, 8VC, Digitalis Ventures,
  Agilent, and others, and raised a $35M Series B in 2024.
image: https://elegenbio.com/wp-content/uploads/2025/08/elegen-mark-200x200-1.png
layout: provider
modified: '2026-10-06'
name: Elegen
nav: Providers
network: true
overview: 'Elegen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Synthetic Biology, DNA Synthesis, Biotechnology, and Genomics.


  Elegen''s developer surface includes developer portal, documentation, support, engineering blog, pricing, signup flow, and 10 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 19.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elegen/elegen-2026-07-25T213112.png
security:
- kind: domain-security
  name: Elegen Domain Security
  slug: elegen-domain-security
  summary_line: TLSv1.3 · DMARC
slug: elegen
tags:
- Company
- Synthetic Biology
- DNA Synthesis
- Biotechnology
- Genomics
- Gene Synthesis
- Life Sciences
- mRNA
- Cell and Gene Therapy
- Synthetic DNA
website: https://elegenbio.com/
---
