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
  href: https://artifacts.apis.io/paxton-ai/security/paxton-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paxton-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.paxton.ai
- group: other
  title: ''
  type: Platform
  url: https://www.paxton.ai/platform
- group: other
  title: ''
  type: Drafting
  url: https://www.paxton.ai/drafting
- group: other
  title: ''
  type: Research
  url: https://www.paxton.ai/research
- group: other
  title: ''
  type: SmallLawFirms
  url: https://www.paxton.ai/small-law-firms
- group: commercial
  title: ''
  type: Pricing
  url: https://www.paxton.ai/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.paxton.ai/signup
- group: start
  title: ''
  type: Login
  url: https://app.paxton.ai/signin
- group: company
  title: ''
  type: Blog
  url: https://www.paxton.ai/blog
- group: auth
  title: ''
  type: Security
  url: https://www.paxton.ai/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paxton.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paxton.ai/privacy
- group: operate
  title: ''
  type: Contact
  url: https://www.paxton.ai/contact
- group: build
  title: ''
  type: GitHub
  url: https://github.com/PaxtonAI
- group: other
  title: ''
  type: Datasets
  url: https://github.com/PaxtonAI/paxton-datasets
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/paxton-ai
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/PaxtonAI
created: '2026-05-24'
description: Paxton AI is a legal AI assistant built for attorneys and law firms, delivering rapid case-law and regulatory research, AI-assisted document drafting, file analysis, deposition and discovery summarization, and specialized workflows for medical chronologies and billing summaries. Founded by Tanguy Chau (CEO) and Michael Ulin and headquartered in Bend, Oregon, the company has raised roughly $28M across a $6M seed round led by WVV Capital and a $22M Series A led by Unusual Ventures, with participation from Kyber Knight and 25Madison. Paxton's platform covers US federal regulations, state laws, and case law across all fifty states, surfaces precise authority-linked citations, and runs in a closed model environment that is SOC 2, ISO 27001, and HIPAA compliant with data never used for model training. The product is delivered as a web SaaS targeted at solo practitioners, small and mid-size firms, and enterprise legal teams across personal injury, family, employment, criminal, and
  corporate practice areas; commercial access is sold via per-seat Individual plans ($499/month or $2,999/year) and a volume-priced Enterprise plan, with a 7-day free trial. Paxton publishes a small public GitHub presence with citator and legal-hallucination benchmark datasets but does not offer a public developer API, SDK, or open-source platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paxton-ai.png
layout: provider
modified: '2026-05-24'
name: Paxton AI
nav: Providers
network: true
overview: 'Paxton AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal, Legal AI, Legal Tech, Legal Research, and Legal Drafting.


  Paxton AI''s developer surface includes pricing, signup flow, engineering blog, GitHub presence, and 14 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 12.1
      score: 6.8
      weight: 0.15
    base: 9.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.47
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/paxton-ai/paxton-ai-2026-06-20T191449.png
security:
- kind: domain-security
  name: Paxton AI Domain Security
  slug: paxton-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: paxton-ai
tags:
- Legal
- Legal AI
- Legal Tech
- Legal Research
- Legal Drafting
- Document Analysis
- Case Law
- Regulations
- Medical Chronologies
- Discovery
- Depositions
- Generative AI
- Vertical AI
- Law Firms
- Attorneys
- Software-as-a-Service
website: https://www.paxton.ai
---
