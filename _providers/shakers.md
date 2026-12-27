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
  url: https://blog.shakersworks.com/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.shakersworks.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.shakersworks.com/
- group: operate
  title: ''
  type: Support
  url: https://know.shakersworks.com/es
- group: start
  title: ''
  type: SignUp
  url: https://app.shakersworks.com/register/talent
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shakersworks.com/es-es/condiciones-generales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shakersworks.com/politica-de-privacidad
- group: auth
  href: https://artifacts.apis.io/shakers/security/shakers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shakers-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/shakers/terms/shakers-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shakers-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shakers/privacy/shakers-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shakers-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shakers/eligibility/shakers-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shakers-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/shakers/data-license/shakers-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shakers-data-license.yml
created: '2026-07-17'
description: Shakers is a Spanish technology platform — "the house of freeworking" — that connects enterprises with vetted, top-tier freelance developers and digital professionals. Its AI-powered products include Shakers AI (a copilot for project scoping and talent matching), Talent Insight (profile and skills analysis), Shakers Verified (technical verification of freelance profiles), and AI Interviews (automated candidate assessment). The platform serves 450+ enterprise clients including Telefónica, EY, BBVA, Microsoft, and HP across a community of 10,000+ tech freelancers. Backed by Partech, Shakers was added to the API Evangelist network as a portfolio-company profile; as of this enrichment pass it publishes a consumer web platform but no public developer or API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shakers.png
layout: provider
modified: '2026-10-06'
name: Shakers
nav: Providers
network: true
overview: 'Shakers is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Freelance, Talent, and Recruiting.


  Shakers'' developer surface includes engineering blog, support, signup flow, and 9 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.42
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shakers/shakers-2026-09-02T155101.png
security:
- kind: domain-security
  name: Shakers Domain Security
  slug: shakers-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shakers
tags:
- Company
- Marketplace
- Freelance
- Talent
- Recruiting
- Future Of Work
- Artificial Intelligence
- Staffing
website: https://www.shakersworks.com/
---
