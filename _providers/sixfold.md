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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/sixfold/security/sixfold-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sixfold-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sixfold/security/sixfold-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sixfold-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sixfold.ai
- group: other
  title: ''
  type: Product
  url: https://www.sixfold.ai/product
- group: company
  title: ''
  type: About
  url: https://www.sixfold.ai/about-us
- group: auth
  title: ''
  type: Security
  url: https://www.sixfold.ai/security
- group: other
  title: ''
  type: ContentHub
  url: https://www.sixfold.ai/content
- group: company
  title: ''
  type: News
  url: https://www.sixfold.ai/content
- group: company
  title: ''
  type: Careers
  url: https://www.sixfold.ai/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.sixfold.ai/contact-us
- group: build
  title: ''
  type: GitHub
  url: https://github.com/sixfold-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sixfold-ai
- group: company
  title: ''
  type: Blog
  url: https://www.sixfold.ai/content
- group: other
  href: https://artifacts.apis.io/sixfold/compliance/sixfold-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sixfold-compliance.yml
created: '2026-05-25'
description: Sixfold is a New York City-headquartered AI company building purpose-built artificial intelligence for insurance underwriting across Property & Casualty and Life & Health lines. Founded by Alex Schmelkin (CEO, previously co-founder of Unqork), Jane Tran (COO), and Brian Moseley (CTO, previously Head of Developer Experience at American Express), Sixfold processes unstructured submissions, automates risk research, produces appetite fit scores, generates cited case narratives, and applies underwriting guidelines consistently across submissions. The platform classifies risk using industry standards (SIC, NAICS, ISO), supports 40+ P&C and Life & Health business lines, and deploys either standalone or via a flexible API into existing underwriting workbench, CRM, and policy administration systems. Customers include Zurich North America, Guardian, Generali GC&C, Skyward Specialty, AXIS, and Mosaic Insurance, collectively representing roughly $265B in gross written premium. The company
  raised a $30M Series B in January 2026 and operates from offices in New York City and Lloyd's of London. Sixfold is the named provider behind these capabilities and is distinct from Cytora, a separate UK-based insurance AI provider. The platform is sold as enterprise SaaS to insurance carriers; there is no public self-serve developer portal, public API reference, SDKs, or open-source release — API integration is delivered under enterprise engagement.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sixfold.png
layout: provider
modified: '2026-05-25'
name: Sixfold
nav: Providers
network: true
overview: 'Sixfold is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Underwriting, Artificial Intelligence, Insurtech, and Property and Casualty.


  Sixfold''s developer surface includes product news, GitHub presence, engineering blog, and 11 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 16.6
      score: 11.4
      weight: 0.15
    base: 10.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.37
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sixfold/sixfold-2026-06-20T194017.png
security:
- kind: domain-security
  name: Sixfold Domain Security
  slug: sixfold-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sixfold Trust Center
  slug: sixfold-trust-center
  summary_line: SOC 2, HIPAA
slug: sixfold
tags:
- Insurance
- Underwriting
- Artificial Intelligence
- Insurtech
- Property and Casualty
- Life and Health
- Risk Assessment
- Submission Triage
- Document Processing
- AI Agents
- Enterprise Saas
website: https://www.sixfold.ai
---
