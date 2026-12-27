---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
- group: commercial
  href: https://artifacts.apis.io/biostate-ai/plans/biostate-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/biostate-ai-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://biostate.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BiostateAI
- group: company
  title: ''
  type: Blog
  url: https://www.biostate.ai/news
- group: commercial
  title: ''
  type: Pricing
  url: https://www.biostate.ai/rna-sequencing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.biostate.ai/sales-tc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.biostate.ai/privacy
- group: other
  title: ''
  type: Publications
  url: https://www.biostate.ai/publications
- group: auth
  href: https://artifacts.apis.io/biostate-ai/security/biostate-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biostate-ai-domain-security.yml
- group: other
  href: https://artifacts.apis.io/biostate-ai/privacy/biostate-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/biostate-ai-privacy-policy.yml
created: '2026-07-17'
description: Biostate AI is a Houston-based precision-health biotechnology company combining proprietary wet-lab chemistry with generative AI to make RNA and DNA sequencing dramatically cheaper and more accessible. Its BIRT (Barcode-Integrated Reverse Transcription) plus PERD (Probes for Excess RNA Depletion) platform delivers Total RNA sequencing from around $60 per sample, and its N-Act and RNAstate AI models turn omics data into clinical insights for autoimmune, cardiovascular, and cancer diagnostics. The company operates a cloud data lake for AI-ready omics data and runs research partnerships across the U.S., India, and China. As of this profile Biostate publishes a marketing and publications site plus open research model repositories on GitHub, but exposes no public developer API, OpenAPI, SDK client library, or developer portal.
image: https://www.biostate.ai/images/logo.png
layout: provider
modified: '2026-07-18'
name: Biostate AI
nav: Providers
network: true
overview: 'Biostate AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, RNA Sequencing, Genomics, and Bioinformatics.


  Biostate AI''s developer surface includes engineering blog, pricing, and 8 more developer resources.'
plans:
- name: Biostate AI Plans Pricing
  plan_count: 2
  slug: biostate-ai-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 15.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.54
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/biostate-ai/biostate-ai-2026-07-25T203102.png
security:
- kind: domain-security
  name: Biostate AI Domain Security
  slug: biostate-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: biostate-ai
tags:
- Company
- Artificial Intelligence
- RNA Sequencing
- Genomics
- Bioinformatics
- Precision Health
- Diagnostics
- Biotechnology
- Machine Learning
website: https://biostate.ai/
---
