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
  href: https://artifacts.apis.io/noetica/security/noetica-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noetica-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.noetica.ai/media/news
- group: company
  title: ''
  type: Website
  url: https://www.noetica.ai/
- group: company
  title: ''
  type: About
  url: https://www.noetica.ai/about-us
- group: company
  title: ''
  type: Careers
  url: https://www.noetica.ai/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.noetica.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.noetica.ai/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/noetica/terms/noetica-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/noetica-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/noetica/privacy/noetica-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/noetica-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/noetica/eligibility/noetica-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/noetica-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/noetica/ai-preferences/noetica-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/noetica-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/noetica/data-license/noetica-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/noetica-data-license.yml
created: '2026-07-17'
description: Noetica AI is a New York-based legal and financial market-intelligence platform that uses natural language processing and a proprietary knowledge graph to extract, benchmark, and analyze deal terms from millions of public and private transactions. It serves transactional attorneys, capital-markets and M&A lawyers, credit and private-lending professionals, and legal-innovation teams at leading global law firms, delivering real-time quantitative and qualitative benchmarking across 60+ transaction types. Backed by Lightspeed Venture Partners and Thomson Reuters Ventures. As of this profiling Noetica exposes no public API, developer portal, SDKs, documentation, or /.well-known discovery surface; it operates as an enterprise B2B SaaS platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/noetica.png
layout: provider
modified: '2026-10-06'
name: Noetica
nav: Providers
network: true
overview: 'Noetica is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal Tech, Finance, Deal Intelligence, and Market Data.


  Noetica''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 20.6
      score: 14.4
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.73
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/noetica/noetica-2026-08-07T185428.png
security:
- kind: domain-security
  name: Noetica Domain Security
  slug: noetica-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: noetica
tags:
- Company
- Legal Tech
- Finance
- Deal Intelligence
- Market Data
- Artificial Intelligence
- Natural Language Processing
- Capital Markets
- Mergers and Acquisitions
website: https://www.noetica.ai/
---
