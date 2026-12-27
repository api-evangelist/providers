---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Matrix is Hebbia''s flagship AI workspace for reasoning across unstructured enterprise documents at scale. It runs spreadsheet-style queries (rows and columns) over very large document sets to extract '
  name: Hebbia Matrix
  slug: hebbia-matrix
- description: Hebbia connects to enterprise content stores and financial data providers to make their contents searchable and reasoning-ready inside Matrix. Connectors include enterprise data systems (Snowflake, AW
  name: Hebbia Connectors
  slug: hebbia-connectors
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/hebbia/plans/hebbia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hebbia-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hebbia/rate-limits/hebbia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hebbia-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hebbia/finops/hebbia-finops.yml
  title: ''
  type: FinOps
  url: finops/hebbia-finops.yml
- group: auth
  href: https://artifacts.apis.io/hebbia/security/hebbia-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hebbia-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hebbia/security/hebbia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hebbia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hebbia.com/
- group: company
  title: ''
  type: Blog
  url: https://www.hebbia.com/blog
- group: operate
  title: ''
  type: Community
  url: https://forum.hebbia.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hebbia/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hebbia.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hebbia.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.hebbia.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.hebbia.com/careers
- group: other
  href: https://artifacts.apis.io/hebbia/privacy/hebbia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hebbia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hebbia/compliance/hebbia-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hebbia-compliance.yml
created: '2026-05-23'
description: Hebbia provides institutional-grade AI for finance and high-stakes enterprise work, centered on its Matrix product that reasons across massive volumes of unstructured documents. The platform connects to enterprise data sources such as Snowflake, AWS S3, SharePoint, Box, Dropbox, and Egnyte, and financial data providers including FactSet, S&P Capital IQ, PitchBook, Guidepoint, and Thirdbridge. Hebbia is a sales-led enterprise product without a fully public developer portal; API and integration access is granted to customers through their account team.
finops:
- has_sources: false
  method: generated
  name: Hebbia Finops
  primary_unit: ''
  service_category: API
  slug: hebbia-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hebbia.png
layout: provider
modified: '2026-05-23'
name: Hebbia
nav: Providers
network: true
overview: 'Hebbia is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Document AI, Due Diligence, Enterprise Search, and Financial Services.


  Hebbia''s developer surface includes engineering blog, support, and 13 more developer resources.'
plans:
- name: Hebbia Plans Pricing
  plan_count: 1
  slug: hebbia-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: Hebbia Rate Limits
  slug: hebbia-rate-limits
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 17.9
      score: 10.9
      weight: 0.15
    base: 14.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hebbia/hebbia-2026-06-20T182608.png
security:
- kind: domain-security
  name: Hebbia Domain Security
  slug: hebbia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Hebbia Trust Center
  slug: hebbia-trust-center
  summary_line: SOC 2, GDPR
slug: hebbia
tags:
- Artificial Intelligence
- Document AI
- Due Diligence
- Enterprise Search
- Financial Services
- Generative AI
- Investment Research
- Knowledge
- Matrix
- RAG
- Research
- Unstructured Data
website: https://www.hebbia.com/
---
